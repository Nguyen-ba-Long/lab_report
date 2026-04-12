# door_access.py
# Mohammed
# handles door access for the smart office

import datetime

# doors and whos allowed in each one
door_permissions = {
    "main_entrance": ["admin", "staff"],
    "server_room": ["admin"],
    "office": ["admin", "staff"],
    "managers_room": ["admin"]
}

def access_door(username, role, door):
    
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if door not in door_permissions:
        print("door not found", flush=True)
        return False

    if role in door_permissions[door]:
        print(f"{username} can enter {door}", flush=True)
        with open("access_log.txt", "a") as f:
            f.write(f"{now} {username} tried to enter {door} - GRANTED\n")
        return True
    
    else:
        print(f"{username} cannot enter {door}", flush=True)
        with open("access_log.txt", "a") as f:
            f.write(f"{now} {username} tried to enter {door} - DENIED\n")
        return False