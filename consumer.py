from kafka import KafkaConsumer
from validator import validate

consumer = KafkaConsumer(
    "fitness-club",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    group_id="fitness-group"
)

print("Fitness Club Consumer started. Waiting for messages...")
print("-" * 50)

for msg in consumer:
    message = msg.value.decode("utf-8")

    if validate(message):
        print("✅ VALID:", message)
    else:
        print("❌ NOT VALID:", message)
    print("-" * 50)