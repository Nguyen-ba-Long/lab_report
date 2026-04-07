from db_manage import *

add_sensor("temperature", "room 1")
add_devices("AC", "cooling", "room 1")

insert_sensor_data(1,32.1)

data = get_latest_data(1)
print("Latest:", data, flush=True)