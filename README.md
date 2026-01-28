# 🚀 API-First Video App

A professional "Thin Client" mobile application built with **React Native (Expo)** and a **Flask + MongoDB** backend. This project demonstrates strict separation of concerns, secure authentication, and advanced system design patterns.

## 🌟 Key Features

### 🧱 Architecture (Core)
* **Thin Client:** Mobile app contains **zero business logic**. [cite_start]It strictly renders API data[cite: 2].
* [cite_start]**Secure Auth:** JWT-based Authentication with **Rate Limiting** (5 requests/min)[cite: 7, 10].
* **Video Wrapper Strategy:** Implements **"Option B"** (Token Exchange). [cite_start]The app never sees raw YouTube IDs; it requests signed short-lived tokens for playback[cite: 9].

### 🏆 Bonus Features Implemented
* [cite_start]**📊 Video Analytics:** Tracks user watch history via a "fire-and-forget" endpoint (`/video/<id>/watch`)[cite: 10].
* [cite_start]**🔄 Pull-to-Refresh:** Dashboard supports pull-to-refresh, serving randomized content via MongoDB Aggregations[cite: 10].
* [cite_start]**🛡️ Token Expiry Handling:** Global Axios interceptor automatically logs users out when sessions expire[cite: 10].
* [cite_start]**📜 Professional Logging:** Structured file logging (`logs/video_app.log`) for debugging production issues[cite: 10].
* **🎨 UI Polish:** Netflix-style **Dark Mode** interface.

---

## 🛠️ Tech Stack

* **Frontend:** React Native (Expo), Axios, Expo SecureStore.
* **Backend:** Python Flask, Flask-JWT-Extended, Flask-Limiter.
* **Database:** MongoDB.
* **DevOps:** Docker support included.

---

## 🚀 Setup Instructions

### 1. Backend Setup
The backend serves the API and handles all logic.

1.  Navigate to the backend folder:
    ```bash
    cd backend
    ```
2.  Create and activate virtual environment:
    ```bash
    # Linux/Mac/WSL
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Configure Environment:
    * Create a `.env` file (copy from `.env.example`).
    * Ensure MongoDB is running locally or provide a URI.
5.  **Seed the Database:**
    ```bash
    python seed_db.py
    ```
6.  Run the Server:
    ```bash
    python run.py
    ```
    *Server runs on `http://0.0.0.0:5000`*

### 2. Frontend Setup (Mobile)
Ensure your phone is on the same Wi-Fi as your computer.

1.  Navigate to the frontend folder:
    ```bash
    cd frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  **Critical Configuration:**
    * Open `services/api.js`.
    * Update `API_URL` to your computer's local IP address (e.g., `http://192.168.1.XX:5000`).
4.  Run Expo:
    ```bash
    npx expo start --tunnel
    ```
5.  Scan the QR code with the **Expo Go** app on your phone.

---
