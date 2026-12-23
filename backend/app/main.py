import asyncio, os
from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .database import db
from .routes.api import r
from .services.auth import hash_pw
from .simulator import engine
from .websocket import hub
@asynccontextmanager
async def life(app):
    email, pw = os.getenv("ADMIN_EMAIL"), os.getenv("ADMIN_PASSWORD")
    if email and pw:
        db.execute("INSERT OR IGNORE INTO users(email,name,pw,role) VALUES(?,'Admin',?,'admin')", (email.lower(), hash_pw(pw)))
    task = asyncio.create_task(engine.run())
    yield
    task.cancel()
app = FastAPI(lifespan=life)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(r)
@app.websocket("/ws")
async def ws(socket: WebSocket, matchId: str = "demo", since: int = 0):
    if matchId != "demo": return await socket.close(1008)
    await hub.serve(socket, matchId, since)
dist = os.path.join(os.path.dirname(__file__), "../../frontend/dist")
if os.path.isdir(dist): app.mount("/", StaticFiles(directory=dist, html=True))
