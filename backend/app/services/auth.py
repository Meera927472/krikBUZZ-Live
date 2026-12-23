import base64, hashlib, hmac, json, os, secrets, time
from fastapi import Header, HTTPException
from ..database import db
KEY = os.getenv("SECRET_KEY", secrets.token_hex(32)).encode()
def hash_pw(pw, salt=None):
    salt = salt or secrets.token_hex(16)
    return salt + "$" + hashlib.pbkdf2_hmac("sha256", pw.encode(), salt.encode(), 100_000).hex()
def check_pw(pw, stored): return hmac.compare_digest(hash_pw(pw, stored.split("$")[0]), stored)
def sign(body): return hmac.new(KEY, body.encode(), "sha256").hexdigest()
def token(uid):
    body = base64.urlsafe_b64encode(json.dumps([uid, time.time() + 86400 * 7]).encode()).decode()
    return f"{body}.{sign(body)}"
async def current_user(authorization: str = Header("")):
    try:
        body, sig = authorization.removeprefix("Bearer ").split(".")
        assert hmac.compare_digest(sig.encode(), sign(body).encode())
        uid, exp = json.loads(base64.urlsafe_b64decode(body))
        assert exp > time.time()
        return dict(db.execute("SELECT id,email,name,role FROM users WHERE id=?", (uid,)).fetchone())
    except Exception:
        raise HTTPException(401, "Please log in")
