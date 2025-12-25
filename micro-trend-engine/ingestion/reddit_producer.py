import json
import time
import random
from faker import Faker
from kafka import KafkaProducer

# Kafka configuration
KAFKA_BROKER = 'localhost:9092'
TOPIC = 'reddit-stream'

# Initialize Faker
fake = Faker()

# Subreddits and keywords
subreddits = ['r/technology', 'r/programming', 'r/AI', 'r/cryptocurrency', 'r/futurology']
keywords = ['AI', 'Machine Learning', 'Blockchain', 'Crypto', 'NFT', 'Metaverse', 'Sustainability', 'Remote Work', 'Electric Vehicles', 'Space Travel']

def generate_post():
    """Generate a simulated Reddit post."""
    post = {
        'id': fake.uuid4(),
        'subreddit': random.choice(subreddits),
        'title': fake.sentence() + ' ' + random.choice(keywords),
        'text': fake.paragraph(),
        'author': fake.user_name(),
        'timestamp': int(time.time() * 1000),
        'score': random.randint(-10, 1000),
        'num_comments': random.randint(0, 500)
    }
    return post

def main():
    producer = KafkaProducer(
        bootstrap_servers=[KAFKA_BROKER],
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    print("Starting Reddit producer...")
    while True:
        post = generate_post()
        producer.send(TOPIC, post)
        print(f"Sent post: {post['title'][:50]}...")
        time.sleep(random.uniform(1.0, 3.0))  # Simulate real-time streaming

if __name__ == "__main__":
    main()