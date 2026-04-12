from broker_setup import broker, port, topic, client_id 
import paho.mqtt.client as mqtt
import json
import random
import time

client = mqtt.Client(client_id)
client.connect(broker, port)
client.loop_start()

while True:
    light_intensity = random.randint(0, 1500)
    if 271 <= light_intensity < 1000:
        client.publish(topic,"Open")
    else:
        client.publish(topic,"Close")
    time.sleep(10)

    