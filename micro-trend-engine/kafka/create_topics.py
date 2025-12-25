from kafka.admin import KafkaAdminClient, NewTopic

# Kafka configuration
KAFKA_BROKER = 'localhost:9092'

def create_topics():
    admin_client = KafkaAdminClient(
        bootstrap_servers=[KAFKA_BROKER],
        client_id='topic_creator'
    )

    topics = [
        NewTopic(name='twitter-stream', num_partitions=3, replication_factor=1),
        NewTopic(name='reddit-stream', num_partitions=3, replication_factor=1),
        NewTopic(name='processed-trends', num_partitions=3, replication_factor=1)
    ]

    try:
        admin_client.create_topics(new_topics=topics, validate_only=False)
        print("Topics created successfully.")
    except Exception as e:
        print(f"Error creating topics: {e}")
    finally:
        admin_client.close()

if __name__ == "__main__":
    create_topics()