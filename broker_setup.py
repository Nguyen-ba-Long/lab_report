import paho.mqtt.client as mqtt

broker = "broker.hivemq.com"
port = 1883  # Incorrect MQTT port should be (1883)

def create_client(client_id):
    client = mqtt.Client(client_id)
    try:
        client.connect(broker, port)
        print("Connected successfully")
    except Exception as e:
        print("There was an error:", e)
    client.loop_start()
    return client
