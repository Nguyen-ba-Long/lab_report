from broker_setup import broker, port, topic, client_id
import paho.mqtt.client as mqtt

client = mqtt.Client(client_id=client_id, protocol=mqtt.MQTTv311)

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("Connected successfully")
        client.subscribe(topic)
    else:
        print(f"Connection failed with code {rc}")

def on_message(client, userdata, msg):
    try:
        data = msg.payload.decode()
        print(f"Received: {data}")

        if data == "Open":
            print("Smart curtains are opening")
        elif data == "Close":
            print("Smart curtains are closing")
        else:
            print("Unknown command:", data)

    except Exception as e:
        print("Error processing message:", e)

client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, port, 60)
client.loop_forever()