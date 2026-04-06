# mqtt_security.py
# Mohammed
# this handles secure mqtt messaging for the smart office

import paho.mqtt.client as mqtt

broker = "broker.hivemq.com"
port = 1883
username = "smart_office"
password = "securepass123"

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("connected to mqtt broker", flush=True)
    else:
        print("connection failed", flush=True)

def send_secure_message(topic, message):
    client = mqtt.Client()
    client.username_pw_set(username, password)
    client.on_connect = on_connect
    client.connect(broker, port)
    client.publish(topic, message)
    client.disconnect()
    print(f"message sent to {topic}", flush=True)