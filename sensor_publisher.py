import time
import random  
from mqtt.broker_setup import create_client  
client = create_client("MotionSensor")
while True:
    # Randomly choose whether motion is detected or not
    motion = random.choice(["Motion", "None"])
    # Randomly generate a temperature between 15°C and 20°C

