#! python
# connect_mqtt-database.py // this to connect mqtt to database which get info to update 

from db_manage import insert_sensor_data
import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):

     sensor_value = float(msg.payload.decode())

     insert_sensor_data(
          sensor_id = 1,
          value = sensor_value
     )

     print(f"Topic: {msg.topic} | Data stored: {sensor_value}", flush=True)

client = mqtt.Client()

client.on_message = on_message

client.connect("broker.hivemq.com", 1883, 60)

client.subscribe("sensor/temperature")

client.loop_forever()