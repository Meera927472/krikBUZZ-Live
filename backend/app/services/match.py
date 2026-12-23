import json
from ..database import db
def balls(mid, since=0):
    return [json.loads(r["data"]) for r in db.execute("SELECT data FROM balls WHERE match=? AND seq>? ORDER BY seq", (mid, since))]
def innings_balls(mid, inn):
    return [json.loads(r[0]) for r in db.execute("SELECT data FROM balls WHERE match=? AND innings=? ORDER BY seq", (mid, inn))]
def last_ball(mid):
    r = db.execute("SELECT data FROM balls WHERE match=? ORDER BY seq DESC LIMIT 1", (mid,)).fetchone()
    return json.loads(r[0]) if r else None
def score(bs):
    runs = sum(b["total"] for b in bs); wk = sum(b["wicket"] for b in bs); legal = sum(not b["extra"] for b in bs)
    return {"runs": runs, "wickets": wk, "overs": f"{legal//6}.{legal%6}", "run_rate": round(runs*6/legal, 2) if legal else 0}
def over_done(bs, over): return sum(not b["extra"] for b in bs if b["over"] == over) >= 6
def innings_done(bs): return bool(bs) and (score(bs)["wickets"] >= 10 or over_done(bs, 20))
def next_over(mid):
    """The only over open for predictions: the next one that has not started."""
    b = last_ball(mid)
    if not b: return 1, 1
    if b["over"] >= 20 or innings_done(innings_balls(mid, b["innings"])): return b["innings"] + 1, 1
    return b["innings"], b["over"] + 1
BUCKETS = ["0-5", "6-10", "11+"]
def points(pred, runs):
    actual = 0 if runs <= 5 else 1 if runs <= 10 else 2
    gap = abs(BUCKETS.index(pred) - actual)
    return 10 if gap == 0 else 3 if gap == 1 else 0
def score_over(mid, inn, over, runs):
    for r in db.execute("SELECT user,bucket FROM preds WHERE match=? AND innings=? AND over=? AND points IS NULL", (mid, inn, over)).fetchall():
        db.execute("UPDATE preds SET points=? WHERE match=? AND user=? AND innings=? AND over=?", (points(r["bucket"], runs), mid, r["user"], inn, over))
