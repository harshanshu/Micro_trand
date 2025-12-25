# Kafka Module

This module sets up Kafka for streaming data.

## Setup

1. Start Kafka:
   ```bash
   docker-compose up -d
   ```

2. Create topics:
   ```bash
   pip install -r requirements.txt
   python create_topics.py
   ```

## Topics

- `twitter-stream`: Incoming Twitter data
- `reddit-stream`: Incoming Reddit data
- `processed-trends`: Processed trends from Spark