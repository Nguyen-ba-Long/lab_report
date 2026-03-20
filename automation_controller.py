import time
from mqtt.broker_setup import create_client
# Create an MQTT client for the automation controller
client = create_client("AutomationController")
# Subscribe to the relevant sensor topics
client.subscribe("office/room1/motion")
client.subscribe("office/room1/temp")
def on_message(client, userdata, msg):
    topic = msg.topic             # The topic the message came from
    payload = msg.payload.  # Convert to bytes then to python string ###
    # Motion sensor handling
    if topic == "office/room1/motion":
        if payload == "Motion":
            print("Lights ON")
        else:
            print("Lights OFF")
    # Temperature sensor handling
    elif topic == "office/room1/temp":
        if float(payload) > 25:
            print("Cooling ON")
        else:
            print("Cooling OFF")
client.on_message = on_message
# Start the MQTT loop to listen for incoming messages this means the connection between subscriber and broker stay live
client.loop_start()

