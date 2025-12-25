# Docker Deployment

Dockerfiles and compose file for deploying the entire system.

## Run Full System

```bash
docker-compose up --build
```

This will start:
- Kafka & Zookeeper
- MongoDB
- Elasticsearch
- Backend API
- Frontend Dashboard
- Spark Streaming Job

## Individual Services

To run specific services, use `docker-compose up <service>`.