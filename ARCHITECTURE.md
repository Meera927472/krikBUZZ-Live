# Krikbuzz Live – System Architecture

## 1. Project Overview

Krikbuzz Live is a real-time cricket match centre designed to provide users with live demo match updates, ball-by-ball information, predictions, leaderboard, fan chat, and an Ask the Match feature.

The application uses a React frontend, FastAPI backend, SQLite database, and WebSockets for real-time communication.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Frontend build tool | Vite |
| Backend | Python FastAPI |
| Database | SQLite |
| Real-time communication | WebSockets |
| AI integration | OpenAI-compatible LLM API |
| Deployment | Render |
| Version control | GitHub |

## 3. System Architecture Diagram

```text
              USER
               |
               v
       REACT FRONTEND
          (Vite)
               |
       HTTP REST API
               |
               v
        FASTAPI BACKEND
          /    |     \
         /     |      \
        v      v       v
     AUTH   MATCH    CHAT &
     API    API      ASK API
        \     |       /
         \    |      /
          v   v     v
          SQLITE DATABASE
                |
                v
        MATCH SIMULATOR
                |
                v
          BALL UPDATES
                |
                v
          WEBSOCKET HUB
                |
                v
         REACT FRONTEND
```

## 4. Main Components

### 4.1 Frontend

The frontend is developed using React and Vite.

Responsibilities:
- Display the match dashboard.
- Show match information and ball updates.
- Allow users to submit predictions.
- Display leaderboard information.
- Support fan chat.
- Provide the Ask the Match interface.

### 4.2 Backend

The backend is developed using Python FastAPI.

Responsibilities:
- Handle user registration and login.
- Provide match information.
- Process prediction submissions.
- Manage leaderboard data.
- Handle chat messages and Ask the Match requests.
- Provide ball-by-ball information.
- Manage WebSocket connections.

### 4.3 Database

SQLite is used for persistent data storage.

It stores application information such as:
- User accounts
- Match information
- Ball-by-ball records
- Predictions
- Chat messages

### 4.4 Match Simulator

The simulator generates demo cricket match events and stores ball information in the database.

It helps demonstrate live match updates without requiring an external cricket data provider.

### 4.5 WebSocket Communication

WebSockets provide real-time communication between the backend and frontend.

The client can reconnect using its last received sequence number and retrieve missed updates from the backend.

### 4.6 AI Integration

The application supports an OpenAI-compatible LLM API for the Ask the Match feature.

When an LLM API key is unavailable, fallback keyword-based responses and template-based commentary are used.

## 5. Database Design

The main logical data entities are:

| Entity | Purpose |
|---|---|
| Users | Stores user account information |
| Matches | Stores match information |
| Balls | Stores ball-by-ball match events |
| Predictions | Stores user predictions |
| Chat | Stores fan chat messages |

The backend uses SQLite to persist application data. These are logical entities; the actual database table names and columns are defined by the implementation.

## 6. Application Workflow

1. The user opens the Krikbuzz Live application.
2. The user registers or logs in.
3. The frontend requests match information from the FastAPI backend.
4. The backend retrieves match data from SQLite.
5. The match simulator generates demo ball events.
6. The backend stores the events and makes updates available through WebSockets and API endpoints.
7. Users submit predictions and chat messages.
8. The backend processes requests and stores the relevant data.
9. The leaderboard displays prediction results.

## 7. Important API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Health check |
| POST | `/api/auth/signup` | User registration |
| POST | `/api/auth/login` | User login |
| GET | `/api/matches` | Get matches |
| GET | `/api/matches/{mid}/balls` | Get ball updates |
| POST | `/api/matches/{mid}/predictions` | Submit prediction |
| GET | `/api/matches/{mid}/leaderboard` | Get leaderboard |
| GET | `/api/matches/{mid}/chat` | Get chat messages |
| POST | `/api/matches/{mid}/chat` | Send chat message |
| POST | `/api/matches/{mid}/ask` | Ask match questions |
| POST | `/api/matches/{mid}/simulate` | Trigger match simulation |

## 8. Design Decisions and Trade-offs

### SQLite
SQLite is simple to configure and suitable for a demonstration project. PostgreSQL would be a better choice for larger production workloads.

### WebSockets
WebSockets allow the application to send live updates without repeatedly polling the backend.

### Demo Simulator
A simulator makes it possible to demonstrate match functionality without depending on an external cricket data provider.

### Single Backend Process
The current architecture is suitable for a prototype. Large-scale traffic would require multiple backend instances and a shared messaging system such as Redis Pub/Sub.

## 9. Limitations and Future Improvements

- Improve live scoreboard and ball-feed UI verification.
- Add automated backend and frontend tests.
- Introduce Redis Pub/Sub for multi-instance WebSocket communication.
- Migrate to PostgreSQL for larger workloads.
- Improve AI-powered match insights.
- Add push notifications and Progressive Web App support.
- Improve monitoring and error handling.

## 10. Conclusion

Krikbuzz Live demonstrates a real-time cricket application using React, FastAPI, SQLite, and WebSockets. Its modular architecture supports future improvements in scalability, reliability, and user experience.