import asyncio
from fastapi import WebSocket
from ..services import match
rooms: dict[str, set] = {}
def publish(mid, msg):
    for q in list(rooms.get(mid, ())):
        if q.full():  # slow client: drop it, it reconnects and replays
            rooms[mid].discard(q); q.get_nowait(); q.put_nowait(None)
        else:
            q.put_nowait(msg)
async def serve(ws: WebSocket, mid: str, since: int):
    await ws.accept()
    q = asyncio.Queue(500)
    # No await between these two lines, so no ball can be missed or repeated.
    rooms.setdefault(mid, set()).add(q)
    backlog = match.balls(mid, since)
    async def send():
        for b in backlog: await ws.send_json(b)
        while (m := await q.get()) is not None: await ws.send_json(m)
    async def receive():
        while True: await ws.receive_text()
    tasks = [asyncio.create_task(send()), asyncio.create_task(receive())]
    try:
        done, _ = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        for t in done: t.exception()
    finally:
        rooms[mid].discard(q)
        for t in tasks: t.cancel()
        try: await ws.close()
        except Exception: pass
