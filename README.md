# Krikbuzz Live

Krikbuzz Live is a real-time cricket match centre that provides a live demo match experience with ball updates, predictions, leaderboard, fan chat, and an Ask the Match feature.

## Tech Stack

- **Frontend:** React, Vite
- **Backend:** Python, FastAPI
- **Database:** SQLite
- **Real-time communication:** WebSockets
- **AI integration:** OpenAI-compatible LLM API

## Features

- User signup and login
- Demo cricket match simulator
- Ball-by-ball data through the API
- Match predictions
- Leaderboard
- Fan chat
- Ask the Match feature
- WebSocket connection for real-time updates

*Note: The live scoreboard and ball-feed display are still being verified.*

## Project Setup

### Requirements

- Python 3.10+
- Node.js 18+
- npm

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Backend

Open another terminal:

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

The frontend development server and backend run separately. Use the frontend URL shown in the terminal to open the application.

## Environment Variables

Configure these variables in your backend environment:

- `SECRET_KEY` – application secret key
- `ADMIN_EMAIL` – administrator email
- `ADMIN_PASSWORD` – administrator password
- `DB_PATH` – SQLite database path
- `LLM_URL` – OpenAI-compatible chat completions URL
- `LLM_API_KEY` – LLM API key
- `LLM_MODEL` – model name

Do not commit real passwords, API keys, or secret values to GitHub.

Without an LLM API key, the application uses fallback template commentary, keyword-based Q&A, and word-list moderation.

## API Endpoints

- `GET /api/health`
- `POST /api/auth/signup`
- `POST /api/auth/login`
- `GET /api/matches`
- `GET /api/matches/{mid}/balls`
- `POST /api/matches/{mid}/predictions`
- `GET /api/matches/{mid}/leaderboard`
- `GET /api/matches/{mid}/chat`
- `POST /api/matches/{mid}/chat`
- `POST /api/matches/{mid}/ask`
- `POST /api/matches/{mid}/simulate`

## Architecture and Design Decisions

- React provides the user interface.
- FastAPI handles application APIs and backend logic.
- SQLite stores application data.
- WebSockets support real-time communication.
- The demo simulator generates cricket ball data for the demo match.
- The current implementation is designed as a working demonstration, not a production system for large-scale traffic.

## Walkthrough Answers

**1. How does reconnect work?**

The client sends its last received sequence number when reconnecting. The backend provides missed ball updates so the client can catch up.

**2. How do you avoid invented statistics?**

Match statistics are calculated from stored match data. AI-generated responses should not be treated as the source of official match statistics.

**3. What would happen with 100,000 fans?**

A single backend process and per-client WebSocket connections would become bottlenecks. A scalable version could use multiple backend instances, Redis Pub/Sub, PostgreSQL, and a separate simulator service.

## Assumptions

- The demo match is used to demonstrate live match functionality.
- Predictions are limited to the next available over.
- The demo data is for application testing and demonstration.

## AI Usage Log

AI tools were used for implementation guidance, debugging, code