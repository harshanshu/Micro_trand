# Micro-Trend Detection Engine

A real-time system for detecting micro-trends from social media data using big data technologies.

## Architecture

```
Social Media APIs (Simulated) -> Kafka -> Spark Streaming -> NLP Processing -> MongoDB/Elasticsearch -> FastAPI -> React Dashboard
```

## Components

- **Ingestion**: Simulated producers for Twitter and Reddit data
- **Kafka**: Message queue for streaming data
- **Spark**: Real-time processing with NLP and trend detection
- **NLP**: Text preprocessing, sentiment analysis, keyword extraction
- **Backend**: FastAPI REST API and WebSocket server
- **Frontend**: React dashboard with real-time charts
- **Docker**: Containerized deployment

## Quick Start with Scripts

For Windows:
1. Run `run.bat` to start all services
2. Access dashboard at http://localhost:3000
3. Run `stop.bat` to stop all services

For Docker:
```bash
cd docker
docker-compose up --build
```

### Manual Setup

1. **Kafka**:
   ```bash
   cd kafka
   docker-compose up -d
   python create_topics.py
   ```

2. **MongoDB & Elasticsearch**:
   - Install and start MongoDB on port 27017
   - Install and start Elasticsearch on port 9200

3. **Ingestion**:
   ```bash
   cd ingestion
   pip install -r requirements.txt
   python twitter_producer.py &
   python reddit_producer.py &
   ```

4. **Spark**:
   ```bash
   cd spark
   pip install -r requirements.txt
   python pyspark_streaming.py
   ```

5. **Backend**:
   ```bash
   cd backend
   pip install -r requirements.txt
   python main.py
   ```

6. **Frontend**:
   ```bash
   cd frontend
   npm install
   npm start
   ```

## API Endpoints

- `GET /trends/latest` - Latest trends
- `GET /trends/top` - Top keywords
- `GET /trends/sentiment` - Sentiment distribution
- `WS /ws/trends` - Real-time updates

## Screenshots

[Placeholder for dashboard screenshots]

## Viva Questions

- Explain the architecture and data flow
- How does trend detection work?
- Why use Kafka for streaming?
- How is NLP integrated?
- WebSocket implementation for real-time updates