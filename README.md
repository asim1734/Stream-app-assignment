# API-First Video App

A React Native "Thin Client" application backed by a Flask + MongoDB API.
Implements secure video streaming (Option B) where YouTube IDs are never exposed to the client.

## 🚀 Features
- **JWT Authentication** (Login, Signup, Me)
- **Rate Limiting** on Login (5 attempts/min)
- **Secure Video Playback**: Uses signed short-lived tokens.
- **Thin Client Architecture**: No business logic in the app.

## 🛠️ Setup (Local)

### Backend
1. Navigate to `backend/`
2. Create virtual env: `python3 -m venv venv && source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Setup `.env` (use `.env.example` as a template).
5. Seed Database: `python seed_db.py`
6. Run Server: `python run.py`

### Frontend (Mobile)
1. Navigate to `frontend/`
2. Install dependencies: `npm install`
3. Update IP in `services/api.js` to your machine's IP.
4. Run Expo: `npx expo start --tunnel`
5. Scan with Expo Go app.

## 🐳 Docker Deployment
To run the backend in a container:
```bash
cd backend
docker build -t video-api .
docker run -p 5000:5000 video-api