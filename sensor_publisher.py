import time
import random  
from mqtt.broker_setup import create_client  
client = create_client("MotionSensor")
while True:
    motion = random.choice(["Motion", "None"])
    temp = random.randint(15, 20)

    # Publish motion status
    client.publish("office/room1/motion", motion)
    # Publish temperature as string
    client.publish("office/room1/temp", str(temp)) # Fix temperature reading now published as a string

    print(f"Published temperature = {temp}, Published Motion = {motion}")
    time.sleep(6)