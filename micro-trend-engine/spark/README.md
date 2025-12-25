# Spark Streaming Module

This module processes streaming data from Kafka using PySpark, applies NLP, detects micro-trends, and stores data.

## Setup

1. Install PySpark and dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure Kafka, MongoDB, Elasticsearch are running.

3. Run the streaming job:
   ```bash
   python pyspark_streaming.py
   ```

## Features

- Reads from Kafka topics
- Applies NLP preprocessing
- Detects trends using windowing and statistical methods
- Stores raw data in MongoDB
- Indexes processed data in Elasticsearch