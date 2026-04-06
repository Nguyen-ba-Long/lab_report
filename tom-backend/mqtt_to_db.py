# mqtt_to_db.py
# Listens to MQTT topics and saves sensor readings to the database

import time
from mqtt_client import create_client  # your teammate's MQTT code
from database import db_insert          # your database insert functions

# Create MQTT client
client = create_client("db_listener")  # unique client ID

# Define which topics we are listening to
TOPICS = ["office/temperature", "office/light", "office/occupancy"]

# Callback when a message is received
def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode()
    print(f"Received: {topic} -> {payload}", flush=True)

    try:
        if topic == "office/temperature":
            db_insert.insert_temperature(float(payload))
            print("Saved temperature to DB", flush=True)
        elif topic == "office/light":
            db_insert.insert_light(float(payload))
            print("Saved light to DB", flush=True)
        elif topic == "office/occupancy":
            db_insert.insert_occupancy(int(payload))
            print("Saved occupancy to DB", flush=True)
        else:
            print("Unknown topic", flush=True)
    except Exception as e:
        print("Error saving to DB:", e, flush=True)

# Subscribe to all topics
for topic in TOPICS:
    client.subscribe(topic)

client.on_message = on_message

print("MQTT -> Database listener running...", flush=True)

# Keep script alive
while True:
    time.sleep(1)