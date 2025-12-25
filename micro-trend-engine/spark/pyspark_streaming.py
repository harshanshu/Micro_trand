import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
import json
from nlp.nlp_utils import preprocess_text, tokenize_and_remove_stopwords, analyze_sentiment, extract_keywords
from pymongo import MongoClient
from elasticsearch import Elasticsearch
import numpy as np

# MongoDB and Elasticsearch configs
MONGO_URI = 'mongodb://localhost:27017/'
ES_HOST = 'localhost:9200'

def process_batch(batch_df, batch_id):
    """Process each micro-batch."""
    # Convert to Pandas for easier processing
    pandas_df = batch_df.toPandas()

    # Connect to MongoDB and Elasticsearch
    mongo_client = MongoClient(MONGO_URI)
    db = mongo_client['micro_trends']
    es = Elasticsearch([ES_HOST])

    for _, row in pandas_df.iterrows():
        data = row.asDict()
        text = data.get('text', data.get('title', '') + ' ' + data.get('text', ''))

        # NLP processing
        cleaned_text = preprocess_text(text)
        tokens = tokenize_and_remove_stopwords(cleaned_text)
        sentiment = analyze_sentiment(text)
        keywords = extract_keywords(cleaned_text)

        # Store raw data in MongoDB
        raw_doc = {
            'source': 'twitter' if 'user' in data else 'reddit',
            'data': data,
            'processed_text': cleaned_text,
            'tokens': tokens,
            'sentiment': sentiment,
            'keywords': keywords,
            'timestamp': data.get('timestamp', int(time.time() * 1000))
        }
        db.raw_data.insert_one(raw_doc)

        # For trend detection, we'll aggregate later
        # For now, index processed data in ES
        es_doc = {
            'source': raw_doc['source'],
            'text': cleaned_text,
            'sentiment': sentiment,
            'keywords': keywords,
            'timestamp': raw_doc['timestamp']
        }
        es.index(index='trends', document=es_doc)

def detect_trends(spark):
    """Detect micro-trends using windowing."""
    # Read from Kafka
    kafka_df = spark \
        .readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", "localhost:9092") \
        .option("subscribe", "twitter-stream,reddit-stream") \
        .load()

    # Parse JSON
    schema = StructType([
        StructField("id", StringType()),
        StructField("text", StringType()),
        StructField("title", StringType()),
        StructField("timestamp", LongType()),
        StructField("hashtags", ArrayType(StringType())),
        StructField("user", StringType()),
        StructField("subreddit", StringType())
    ])

    parsed_df = kafka_df.select(
        from_json(col("value").cast("string"), schema).alias("data")
    ).select("data.*")

    # Process in batches
    query = parsed_df \
        .writeStream \
        .foreachBatch(process_batch) \
        .start()

    query.awaitTermination()

def main():
    spark = SparkSession.builder \
        .appName("MicroTrendDetector") \
        .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.4.0") \
        .getOrCreate()

    detect_trends(spark)

if __name__ == "__main__":
    main()