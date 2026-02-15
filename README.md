# AlgoTrade Arena

AlgoTrade Arena is a web-based game for simulating algorithmic trading strategies.

## Features
- **Historical Backtest:** Replay market data to test strategies.
- **Paper Trading:** Real-time simulation (mocked for MVP).
- **Algo Coach:** AI-driven insights on optimal trading moves.

## Tech Stack
- **Backend:** Python (FastAPI), Pandas, TA-Lib (pandas-ta), PostgreSQL/SQLite.
- **Frontend:** React, TypeScript, Tailwind CSS, Recharts.

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 18+

### Backend Setup
1. Navigate to `backend` directory.
2. Create virtual environment:
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
4. Run the server:
   ```sh
   uvicorn backend.main:app --reload --port 8001
   ```
   Server will run at `http://localhost:8001`.

### Frontend Setup
1. Navigate to `frontend` directory.
2. Install dependencies:
   ```sh
   npm install
   ```
3. Run the development server:
   ```sh
   npm run dev
   ```
   App will run at `http://localhost:5173`.

## Deployment (Docker)
We provide an interactive deployment script to set up the entire stack (Backend, Frontend, Database) using Docker Compose.

1. Run the script:
   ```sh
   ./deploy.sh
   ```
2. Follow the prompts to configure your password and ports.
3. Access the app at `http://localhost:3000` (or your chosen port).

## Usage
1. Open the frontend URL.
2. The game will automatically start a demo session for 'TSLA' (Historical Mode).
3. Use the **Order Panel** to Buy/Sell.
4. Watch the **Chart** and **Net Worth** update.
