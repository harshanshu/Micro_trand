import json
import time
import random
from faker import Faker
from kafka import KafkaProducer

# Kafka configuration
KAFKA_BROKER = 'localhost:9092'
TOPIC = 'twitter-stream'

# Initialize Faker for generating fake data
fake = Faker()

# Keywords for micro-trends
keywords = ['AI', 'Machine Learning', 'Blockchain', 'Crypto', 'NFT', 'Metaverse', 'Sustainability', 'Remote Work', 'Electric Vehicles', 'Space Travel']

def generate_tweet():
    """Generate a simulated tweet."""
    tweet = {
        'id': fake.uuid4(),
        'user': fake.user_name(),
        'text': fake.sentence() + ' ' + random.choice(keywords) + ' ' + fake.sentence(),
        'timestamp': int(time.time() * 1000),
        'hashtags': [f'#{random.choice(keywords)}' for _ in range(random.randint(0, 3))],
        'likes': random.randint(0, 1000),
        'retweets': random.randint(0, 500)
    }
    return tweet

def main():
    producer = KafkaProducer(
        bootstrap_servers=[KAFKA_BROKER],
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    print("Starting Twitter producer...")
    while True:
        tweet = generate_tweet()
        producer.send(TOPIC, tweet)
        print(f"Sent tweet: {tweet['text'][:50]}...")
        time.sleep(random.uniform(0.5, 2.0))  # Simulate real-time streaming

if __name__ == "__main__":
    main()