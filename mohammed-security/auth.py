# auth.py - Handles user login and role-based access
# Written by Mohammed - Security & Access Control Developer

import hashlib

# Simulated user database with encrypted passwords
USERS = {
    "admin": {
        "password": hashlib.sha256("admin123".encode()).hexdigest(),
        "role": "admin"
    },
    "staff1": {
        "password": hashlib.sha256("staff123".encode()).hexdigest(),
        "role": "staff"
    },
    "staff2": {
        "password": hashlib.sha256("staff456".encode()).hexdigest(),
        "role": "staff"
    }
}

def login(username, password):
    """Check if username and password are correct"""
    if username not in USERS:
        print(f"❌ Login failed - user '{username}' not found", flush=True)
        return None
    
    hashed = hashlib.sha256(password.encode()).hexdigest()
    
    if USERS[username]["password"] == hashed:
        role = USERS[username]["role"]
        print(f"✅ Login successful! Welcome {username} - Role: {role}", flush=True)
        return role
    else:
        print(f"❌ Login failed - incorrect password for '{username}'", flush=True)
        return None