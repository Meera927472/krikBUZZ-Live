import asyncio, sqlite3, time
from fastapi import APIRouter, Depends, HTTPException
from ..database import db
from ..models.schemas import *
from ..services import auth, match
from ..ai.llm import is_abusive
from ..ai.ask import ask
from ..websocket import hub
from ..simulator import engine
r = APIRouter(prefix="/api")
User = Depends(auth.current_user)
def known(mid: str):
    if mid != "demo": raise HTTPException(404, "Match not found")
    return mid
def session(u): return {"token": auth.token(u["id"]), "user": {k: u[k] for k in ("id", "email", "name", "role")}}
def find(email): return db.execute("SELECT * FROM users WHERE email=?", (email.lower(),)).fetchone()
@r.get("/health")
async def health(): return {"status": "ok"}
@r.post("/auth/signup")
async def signup(b: Signup):
    pw = await asyncio.to_thread(auth.hash_pw, b.password)
    try: db.execute("INSERT INTO users(email,name,pw,role) VALUES(?,?,?,'fan')", (b.email.lower(), b.name, pw))
    except sqlite3.IntegrityError: raise HTTPException(409, "Email already registered")
    return session(find(b.email))
@r.post("/auth/login")
async def login(b: Login):
    u = find(b.email)
    if not u or not await asyncio.to_thread(auth.check_pw, b.password, u["pw"]): raise HTTPException(401, "Wrong email or password")
    return session(u)
@r.get("/matches")
async def matches():
    b = match.last_ball("demo"); inn, over = match.next_over("demo")
    return {"matches": [{"id": "demo", "title": "Chennai Strikers v Mumbai Mariners", "status": "live",
                         "seq": b["seq"] if b else 0, "next": {"innings": inn, "over": over}}]}
@r.get("/matches/{mid}/balls")
async def get_balls(since: int = 0, mid: str = Depends(known)): return {"balls": match.balls(mid, since)}
@r.post("/matches/{mid}/predictions")
async def predict(p: Prediction, mid: str = Depends(known), u=User):
    if (p.innings, p.over) != match.next_over(mid): raise HTTPException(409, "That over is locked or not open yet")
    try: db.execute("INSERT INTO preds VALUES(?,?,?,?,?,NULL)", (mid, u["id"], p.innings, p.over, p.bucket))
    except sqlite3.IntegrityError: raise HTTPException(409, "You already predicted this over")
    return {"ok": True}
@r.get("/matches/{mid}/leaderboard")
async def board(mid: str = Depends(known)):
    q = "SELECT u.name, COALESCE(SUM(p.points),0) points FROM preds p JOIN users u ON u.id=p.user WHERE p.match=? GROUP BY u.id ORDER BY points DESC LIMIT 20"
    return {"leaderboard": [dict(x) for x in db.execute(q, (mid,))]}
recent: dict[int, list] = {}
@r.get("/matches/{mid}/chat")
async def history(mid: str = Depends(known)):
    rows = db.execute("SELECT id,name,text FROM chat WHERE match=? ORDER BY id DESC LIMIT 50", (mid,)).fetchall()
    return {"messages": [dict(x) for x in rows][::-1]}
def limit(uid):
    now = time.time(); hits = [t for t in recent.get(uid, []) if now - t < 10]
    if len(hits) >= 5: raise HTTPException(429, "Slow down: 5 messages per 10 seconds")
    recent[uid] = hits + [now]
@r.post("/matches/{mid}/chat")
async def chat(c: Chat, mid: str = Depends(known), u=User):
    limit(u["id"])
    if await is_abusive(c.text): raise HTTPException(422, "Message blocked by moderation")
    i = db.execute("INSERT INTO chat(match,name,text) VALUES(?,?,?)", (mid, u["name"], c.text)).lastrowid
    hub.publish(mid, {"type": "chat", "id": i, "name": u["name"], "text": c.text})
    return {"ok": True}
@r.post("/matches/{mid}/ask")
async def question(a: Ask, mid: str = Depends(known), u=User): return {"answer": await ask(mid, a.question)}
@r.post("/matches/{mid}/simulate")
async def simulate(mid: str = Depends(known), u=User):
    if u["role"] != "admin": raise HTTPException(403, "Admins only")
    return engine.bowl(mid)
