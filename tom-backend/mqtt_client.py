import paho.mqtt.client as mqtt

broker = "broker.hivemq.com"
port = 1883  # default MQTT port

def create_client(client_id):
    client = mqtt.Client(client_id)  # just pass client_id, no callback_api_version

    try:
        client.connect(broker, port)
        print("Connected successfully", flush=True)
    except Exception as e:
        print("There was an error:", e, flush=True)

    client.loop_start()
    return client