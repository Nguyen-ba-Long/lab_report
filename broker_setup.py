import paho.mqtt.client as mqtt

broker = "broker.hivemq.com"
port = 1883 # Standard MQTT port for HiveMQ broker
# This will allow to reuse this function to create  a publisher or subscriber
def create_client(client_id): 
    client = mqtt.Client(client_id)
    try: # Allow us to catch errors preventing the application from not working if we run into an errror
        client.connect(broker, port)
        print("Connected successfully", flush=True)
    except Exception as e:
        print("There was an error:", e, flush=True)
    client.loop_start()
    return client
