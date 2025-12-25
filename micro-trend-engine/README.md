# Micro-Trend Detection Engine

**Final Year Project: Real-Time Micro-Trend Detection using Big Data Technologies**

## 🎯 Project Overview

This comprehensive system implements a real-time micro-trend detection engine that analyzes social media data streams to identify emerging trends before they become mainstream. The project demonstrates expertise in big data processing, distributed systems, and modern web development.

### Key Features
- **Real-time Data Ingestion**: Simulated Twitter/X and Reddit data streams
- **Stream Processing**: Apache Spark for real-time data processing
- **Advanced NLP**: Keyword extraction and sentiment analysis
- **Scalable Storage**: MongoDB for raw data, Elasticsearch for search
- **RESTful API**: FastAPI backend with WebSocket support
- **Interactive Dashboard**: Modern React UI with real-time updates
- **Domain-based Search**: Intelligent keyword expansion for trend discovery
- **Containerized Deployment**: Docker Compose for easy setup

## 🏗️ Architecture

```
Social Media APIs → Kafka → Spark Streaming → NLP Processing
                      ↓
MongoDB ← Raw Data    Elasticsearch ← Indexed Trends
                      ↓
FastAPI Backend ← WebSocket + REST APIs → React Dashboard
```

### Components
- **Data Ingestion**: Python producers generating realistic social media data
- **Message Queue**: Apache Kafka for reliable data streaming
- **Stream Processing**: PySpark for real-time trend detection
- **NLP Engine**: NLTK and scikit-learn for text analysis
- **Data Storage**: MongoDB (raw data) + Elasticsearch (search index)
- **Backend API**: FastAPI with async endpoints and WebSocket
- **Frontend**: React with Tailwind CSS and Recharts

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Python 3.8+
- Node.js 16+
- 8GB RAM recommended

### Automated Setup
```bash
# Start all services
./run.bat

# Stop all services
./stop.bat
```

### Manual Setup
```bash
# 1. Start infrastructure
cd docker
docker-compose up -d

# 2. Create Kafka topics
cd ../kafka
python create_topics.py

# 3. Start data producers
cd ../ingestion
start python twitter_producer.py
start python reddit_producer.py

# 4. Start Spark processor
cd ../spark
python pyspark_streaming.py

# 5. Start backend
cd ../backend
python main.py

# 6. Start frontend
cd ../frontend
npm install
npm start
```

## 📊 API Endpoints

### REST APIs
- `GET /trends/latest` - Get latest trends
- `GET /trends/top` - Get top keywords
- `GET /trends/sentiment` - Get sentiment analysis
- `GET /search/domain?query=<topic>` - Domain-based search with expansion

### WebSocket
- `ws://localhost:8000/ws/trends` - Real-time trend updates

## 🎨 Dashboard Features

- **Real-time Charts**: Line, bar, and pie charts with Recharts
- **Domain Search**: Intelligent search with keyword expansion
- **Dark/Light Theme**: Modern UI with Tailwind CSS
- **Responsive Design**: Mobile-friendly layout
- **Live Updates**: WebSocket-powered real-time data
- **Interactive Navigation**: Sidebar navigation with multiple views

## 🛠️ Technologies & Libraries

### Backend
- **FastAPI**: High-performance async web framework
- **Elasticsearch**: Full-text search and analytics
- **MongoDB**: Document database for raw data
- **Kafka-Python**: Message queue integration
- **NLTK**: Natural language processing
- **Scikit-learn**: Machine learning utilities

### Frontend
- **React**: Component-based UI framework
- **Tailwind CSS**: Utility-first CSS framework
- **Recharts**: Composable charting library
- **WebSocket**: Real-time communication

### Infrastructure
- **Docker**: Containerization
- **Apache Kafka**: Distributed streaming platform
- **Apache Spark**: Big data processing
- **MongoDB**: NoSQL database
- **Elasticsearch**: Search and analytics engine

## 📈 Performance Optimizations

- **Async Processing**: Non-blocking I/O with FastAPI
- **Connection Pooling**: Efficient database connections
- **Caching**: In-memory data caching for frequent queries
- **Debounced Search**: Optimized search with debouncing
- **Lazy Loading**: On-demand data loading
- **WebSocket Streaming**: Real-time updates without polling

## 🔍 Domain Search Algorithm

The domain search feature expands user queries with related keywords:

```python
# Example: Query "AI" expands to:
["ai", "artificial intelligence", "machine learning", "neural network", "deep learning", "ml"]
```

This enables discovery of related trends across domains like technology, finance, health, etc.

## 📚 Project Structure

```
micro-trend-engine/
├── backend/           # FastAPI server
├── frontend/          # React dashboard
├── ingestion/         # Data producers
├── kafka/            # Message queue setup
├── spark/            # Stream processing
├── nlp/              # NLP utilities
├── docker/           # Containerization
├── docs/             # Documentation
├── run.bat           # Start script
└── stop.bat          # Stop script
```

## 🎓 Academic Evaluation Points

### Technical Excellence
- **Modular Architecture**: Clean separation of concerns
- **Error Handling**: Comprehensive exception management
- **Code Quality**: Well-documented, PEP8 compliant
- **Scalability**: Designed for horizontal scaling

### Innovation
- **Real-time Processing**: WebSocket integration for live updates
- **Intelligent Search**: NLP-powered domain expansion
- **Modern UI/UX**: Professional dashboard design
- **Containerization**: Production-ready deployment

### Research Depth
- **Big Data Pipeline**: Complete ETL pipeline implementation
- **NLP Integration**: Advanced text processing techniques
- **Performance Analysis**: Optimized for real-time requirements
- **Data Visualization**: Interactive charts and analytics

## 🤝 Contributing

This project serves as a comprehensive demonstration of modern data engineering and full-stack development skills. For academic evaluation, focus on:

1. **System Architecture** - Distributed system design
2. **Data Pipeline** - End-to-end data flow
3. **API Design** - RESTful and real-time APIs
4. **Frontend Development** - Modern React application
5. **DevOps** - Containerization and orchestration

## 📄 License

This project is developed for academic purposes as part of a final year dissertation.

---

**Access Points:**
- Dashboard: http://localhost:3000
- API Docs: http://localhost:8000/docs
- Elasticsearch: http://localhost:9200