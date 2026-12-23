"""The LLM only picks an intent. Every number is computed from the database."""
import re
from collections import Counter
from ..services import match
from .llm import llm
INTENTS = {"top_scorer": r"top scorer|most runs", "top_bowler": r"most wickets|best bowler|top bowler",
           "score": r"score|how many runs|run rate|overs", "sixes": r"sixes", "fours": r"fours"}
REFUSE = "I can only answer from this innings' data: score, top scorer, top bowler, fours and sixes."
async def ask(mid, question):
    label = await llm("Classify the question about the CURRENT innings as one of: " + ", ".join(INTENTS) +
                      ", none. Use none for predictions, opinions, specific players, earlier innings or anything else. Reply with the label only.", question)
    if label is None:
        risky = re.search(r"will|predict|who.*win|last|previous|yesterday", question, re.I)
        label = None if risky else next((k for k, p in INTENTS.items() if re.search(p, question, re.I)), None)
    last = match.last_ball(mid)
    if label not in INTENTS or not last: return REFUSE
    bs = match.innings_balls(mid, last["innings"])
    if label == "score":
        s = match.score(bs); return f"{s['runs']}/{s['wickets']} after {s['overs']} overs, run rate {s['run_rate']}."
    if label in ("fours", "sixes"):
        n = sum(b["runs"] == (4 if label == "fours" else 6) for b in bs); return f"{label.title()} this innings: {n}."
    c = Counter()
    for b in bs:
        if label == "top_scorer": c[b["batter"]] += b["runs"]
        elif b["wicket"]: c[b["bowler"]] += 1
    if not c or not max(c.values()): return "Nobody yet this innings."
    best = max(c.values()); names = ", ".join(n for n, v in c.items() if v == best)
    return f"{names}: {best} {'runs' if label == 'top_scorer' else 'wicket(s)'} this innings."
