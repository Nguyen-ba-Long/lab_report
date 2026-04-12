# security.py
# Mohammed
# main file that runs the whole security system

from auth import login
from door_access import access_door
from mqtt_security import send_secure_message

print("=== Smart Office Security System ===", flush=True)

username = input("enter username: ")
password = input("enter password: ")

role = login(username, password)

if role is None:
    print("access denied - incorrect login", flush=True)
else:
    print(f"logged in as {username} with role: {role}", flush=True)
    
    door = input("enter door name (main_entrance, server_room, office, managers_room): ")
    
    result = access_door(username, role, door)
    
    if result:
        send_secure_message("office/door/access", f"{username} was granted access to {door}")
    else:
        send_secure_message("office/door/access", f"{username} was denied access to {door}")