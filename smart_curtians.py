from broker_setup import broker, port, topic, client_id
import paho.mqtt.client as mqtt

client = mqtt.Client(client_id=client_id, protocol=mqtt.MQTTv311)

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("Connected successfully")
        client.subscribe(topic)
    else:
        print(f"Connection failed with code {rc}")

