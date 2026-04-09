import random  
from broker_setup import create_client  
import time
client = create_client("MotionSensor")
while True:
    motion = random.choice([0, 1])
    temp = random.randint(15, 35)
    # Publish motion status
    client.publish("office/occupancy", motion)
    # Publish temperature as string
    client.publish("office/temperature", str(temp)) # Fix temperature reading now published as a string
    print(f"Published temperature = {temp}, Published Motion = {motion}", flush=True)
    time.sleep(6)