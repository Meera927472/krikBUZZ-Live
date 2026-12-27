# Krikbuzz Live

## Run (Python 3.10+, Node 18+)
    cd frontend && npm install && npm run build
    cd ../backend && pip install -r requirements.txt
    uvicorn app.main:app --port 8000
Open http://localhost:8000. For development, run `npm run dev` in frontend.
The demo match bowls every 2 seconds.

## Environment variables
SECRET_KEY (set in production), ADMIN_EMAIL, ADMIN_PASSWORD, DB_PATH,
LLM_URL (full OpenAI-compatible chat completions URL), LLM_API_KEY, LLM_MODEL.
Without an LLM key: template commentary, keyword Q&A, word-list moderation.

## Walkthrough answers
- Reconnect: the client sends its last seq. The hub registers its queue and reads the backlog with no await between, so nothing is missed or repeated.
- No invented stats: the LLM only picks a question type; numbers are computed from the database. Commentary containing digits is rejected.
- At 100,000 fans: the single process breaks first (per-client fan-out and sockets). Then SQLite writes. Fix: several hub instances with Redis pub/sub, Postgres, and one separate simulator.

## Assumptions
"3 for the next one" means an adjacent bucket. Only the next over is open for predictions.

## Not included
Tests, Redis scaling, AI innings summary, push, PWA, voice.

:::writing{variant="standard" id="62843"}
# Krikbuzz Live

A real-time cricket match centre with live scores, ball-by-ball updates, predictions, leaderboard, fan chat, and Ask the Match.

## Tech Stack

- Frontend: React, Vite
- Backend: Python FastAPI
- Database: SQLite
- Real-time updates: WebSockets
- AI integration: OpenAI-compatible LLM API

## Run (Python 3.10+, Node 18+)

```bash
cd frontend
npm install
npm run build

cd ../backend
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

Open http://localhost:8000.

For frontend development, run `npm run dev` inside the frontend folder.

The demo match simulator generates balls continuously.

## Environment Variables

- SECRET_KEY (set in production)
- ADMIN_EMAIL
- ADMIN_PASSWORD
- DB_PATH
- LLM_URL (full OpenAI-compatible chat completions URL)
- LLM_API_KEY
- LLM_MODEL

Without an LLM key: template commentary, keyword Q&A, and word-list moderation are used.

## Feature Status

- [x] User signup and login
- [x] Demo match simulator
- [x] Ball-by-ball API
- [x] Predictions
- [x] Leaderboard
- [x] Fan chat
- [x] Ask the Match
- [x] WebSocket connection
- [ ] Fully verified live scoreboard and feed UI
- [ ] Automated tests
- [ ] Redis-based scaling

## Walkthrough Answers

- **Reconnect:** The client sends its last sequence number. The hub registers its queue and reads the backlog with no await between, so nothing is missed or repeated.
- **No invented stats:** The LLM only picks a question type; numbers are computed from the database. Commentary containing digits is rejected.
- **At 100,000 fans:** The single process breaks first due to per-client fan-out and sockets. Then SQLite writes become a bottleneck. The proposed fix is multiple hub instances with Redis pub/sub, PostgreSQL, and a separate simulator.

## Assumptions

- "3 for the next one" means an adjacent bucket.
- Only the next over is open for predictions.

## AI Usage Log

AI tools were used for debugging, code review, documentation assistance, and implementation guidance.

I reviewed and tested suggested changes and understand the project architecture and code.

## Not Included

- Automated tests
- Redis scaling
- AI innings summary
- Push notifications
- PWA
- Voice features
:::