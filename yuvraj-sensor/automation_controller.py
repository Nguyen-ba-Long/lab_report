import time
from mqtt.broker_setup import create_client
# Create an MQTT client for the automation controller
client = create_client("AutomationController")
# Subscribe to the relevant sensor topics
client.subscribe("office/room1/motion")
client.subscribe("office/room1/temp")
def on_message(client, userdata, msg):
    topic = msg.topic.decode()           # Changed to decode to a string
    payload = msg.payload.  # Convert to bytes then to python string ###
    # Motion sensor handling
    if topic == "office/room1/motion":
        if payload == "Motion":
            print("Lights ON", flush=True)
        else:
            print("Lights OFF", flush=True)

    # Temperature sensor
    elif topic == "office/room1/temp":
        if float(payload) > 25:
            print("Cooling ON", flush=True)
        else:
            print("Cooling OFF", flush=True)
            
client.on_message = on_message
# Keep connection alive
client.loop_start()
# Prevent script from exiting
while True:
    time.sleep(1)

