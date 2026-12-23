import asyncio, json, logging, random
from ..database import db
from ..services import match
from ..websocket import hub
from ..ai.llm import commentary
BAT = ["A. Rao","V. Sen","K. Iyer","R. Das","M. Khan","S. Nair","J. Gill","P. Roy","T. Ali","N. Jain","D. Bose"]
BOWL = ["L. Perera","B. Starr","O. Khalid","H. Boult","C. Naidoo"]
tasks = set()
async def comment(mid, b):
    b["commentary"] = await commentary(b)
    db.execute("UPDATE balls SET data=? WHERE match=? AND seq=?", (json.dumps(b), mid, b["seq"]))
    hub.publish(mid, {"type": "commentary", "seq": b["seq"], "text": b["commentary"]})
def bowl(mid="demo"):
    last = match.last_ball(mid)
    inn = last["innings"] if last else 1
    bs = match.innings_balls(mid, inn)
    if match.innings_done(bs): inn, bs = inn + 1, []
    over = 1
    if bs: over = bs[-1]["over"] + match.over_done(bs, bs[-1]["over"])
    striker, other, nxt = 0, 1, 2
    for i, p in enumerate(bs):  # rebuild who is on strike; survives restarts
        if p["wicket"]: striker, nxt = nxt, nxt + 1
        elif p["runs"] % 2: striker, other = other, striker
        if match.over_done(bs[:i+1], p["over"]) and not p["extra"]: striker, other = other, striker
    x = random.random()
    extra = "wd" if x < .04 else "nb" if x < .05 else None
    wicket = not extra and x > .95
    runs = 0 if wicket or extra == "wd" else random.choices([0,1,2,3,4,6], [35,35,10,2,12,6])[0]
    b = {"type": "ball", "seq": (last["seq"] if last else 0) + 1, "innings": inn, "over": over,
         "batter": BAT[striker], "bowler": BOWL[(over - 1) % 5], "runs": runs, "extra": extra,
         "total": runs + bool(extra), "wicket": wicket, "commentary": None}
    bs.append(b)
    b["score"] = match.score(bs)
    db.execute("INSERT INTO balls VALUES(?,?,?,?,?)", (mid, b["seq"], inn, over, json.dumps(b)))
    hub.publish(mid, b)
    if match.over_done(bs, over) or match.innings_done(bs):
        match.score_over(mid, inn, over, sum(p["total"] for p in bs if p["over"] == over))
        hub.publish(mid, {"type": "leaderboard"})
    t = asyncio.create_task(comment(mid, dict(b))); tasks.add(t); t.add_done_callback(tasks.discard)
    return b
async def run():
    while True:
        try: bowl()
        except Exception: logging.exception("simulator")
        await asyncio.sleep(2)
