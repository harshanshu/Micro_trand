# Data Ingestion Module

This module contains simulated producers for Twitter and Reddit data streaming.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure Kafka is running (see kafka/ folder).

3. Run producers:
   ```bash
   python twitter_producer.py
   python reddit_producer.py
   ```

## Description

- `twitter_producer.py`: Generates fake tweets with hashtags and sends to 'twitter-stream' topic.
- `reddit_producer.py`: Generates fake Reddit posts and sends to 'reddit-stream' topic.

Data is simulated since real APIs require authentication and rate limits.