# Backend API Module

FastAPI backend exposing REST APIs and WebSocket for trend data.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure Elasticsearch and MongoDB are running.

3. Run the server:
   ```bash
   python main.py
   ```

## Endpoints

- `GET /trends/latest`: Latest trends
- `GET /trends/top`: Top keywords
- `GET /trends/sentiment`: Sentiment analysis
- `WS /ws/trends`: Real-time updates