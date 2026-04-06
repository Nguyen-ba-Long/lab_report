# dummy_sensor.py
# Simulates sensors by publishing random data to MQTT topics

import time
import random
from mqtt_client import create_client

client = create_client("dummy_sensor")

TOPICS = ["office/temperature", "office/light", "office/occupancy"]

while True:
    temperature = round(random.uniform(20.0, 25.0), 1)  # random °C
    light = round(random.uniform(200, 800), 1)          # arbitrary units
    occupancy = random.choice([0, 1])                  # 0=empty, 1=occupied

    client.publish("office/temperature", temperature)
    client.publish("office/light", light)
    client.publish("office/occupancy", occupancy)

    print(f"Published -> Temp: {temperature}, Light: {light}, Occupancy: {occupancy}", flush=True)
    time.sleep(5)  # send every 5 seconds