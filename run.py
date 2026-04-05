"""
run.py - Smart Office Launcher
Place this in the frontend/ folder and run it to start everything at once.

Starts:
  1. dummy_sensor.py      — publishes fake sensor data to MQTT
  2. mqtt_to_db.py        — receives MQTT messages and writes to the DB
  3. app.py               — the Flask web dashboard

Press Ctrl+C to shut everything down cleanly.
"""

import subprocess
import threading
import sys
import os
import time

# ── Resolve paths relative to this file ──────────────────────────────────────
HERE    = os.path.dirname(os.path.abspath(__file__))
ROOT    = os.path.join(HERE, "..")  # project root

PYTHON  = sys.executable  # use the same Python that's running this script

PROCESSES = [
    {
        "name":   "Sensor (dummy_sensor)",
        "cmd":    [PYTHON, "dummy_sensor.py"],
        "cwd":    os.path.join(ROOT, "backend"),
        "color":  "\033[94m",   # blue
    },
    {"""
run.py - Smart Office Launcher
Place this in the frontend/ folder and run it to start everything at once.

Starts:
  1. dummy_sensor.py      — publishes fake sensor data to MQTT
  2. mqtt_to_db.py        — receives MQTT messages and writes to the DB
  3. app.py               — the Flask web dashboard

Press Ctrl+C to shut everything down cleanly.
"""

import subprocess
import threading
import sys
import os
import time

# ── Resolve paths relative to this file ──────────────────────────────────────
HERE    = os.path.dirname(os.path.abspath(__file__))
ROOT    = os.path.join(HERE, "..")  # project root

PYTHON  = sys.executable  # use the same Python that's running this script

PROCESSES = [
    {
        "name":   "Sensor (dummy_sensor)",
        "cmd":    [PYTHON, "dummy_sensor.py"],
        "cwd":    os.path.join(ROOT, "backend"),
        "color":  "\033[94m",   # blue
    },
    {
        "name":   "MQTT→DB (mqtt_to_db)",
        "cmd":    [PYTHON, "mqtt_to_db.py"],
        "cwd":    os.path.join(ROOT, "backend"),
        "color":  "\033[92m",   # green
    },
    {
        "name":   "Flask (app)",
        "cmd":    [PYTHON, "app.py"],
        "cwd":    HERE,
        "color":  "\033[93m",   # yellow
    },
    {
        "name":   "Sensor Publisher",
        "cmd":    [PYTHON, "sensor_publisher.py"],
        "cwd":    os.path.join(ROOT, "sensor"),
        "color":  "\033[35m",   # purple
    },
]

RESET = "\033[0m"
RED   = "\033[91m"
BOLD  = "\033[1m"

running_procs = []

def stream_output(proc, name, color):
    """Reads stdout/stderr from a subprocess and prints it with a label."""
    for line in iter(proc.stdout.readline, b""):
        text = line.decode(errors="replace").rstrip()
        if text:
            print(f"{color}[{name}]{RESET} {text}")
    # If the process ends unexpectedly, flag it
    if proc.poll() is not None and proc.returncode != 0:
        print(f"{RED}[{name}] exited with code {proc.returncode}{RESET}")

def start_processes():
    for p in PROCESSES:
        if not os.path.isdir(p["cwd"]):
            print(f"{RED}[launcher] Directory not found: {p['cwd']} — skipping {p['name']}{RESET}")
            continue

        print(f"{BOLD}[launcher] Starting {p['name']}...{RESET}")

        proc = subprocess.Popen(
            p["cmd"],
            cwd=p["cwd"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,   # merge stderr into stdout
        )

        running_procs.append(proc)

        # Each process gets its own thread so their output doesn't block each other
        t = threading.Thread(
            target=stream_output,
            args=(proc, p["name"], p["color"]),
            daemon=True,
        )
        t.start()

        # Small delay so startup messages don't all print at once
        time.sleep(1.5)

def shutdown():
    print(f"\n{BOLD}[launcher] Shutting down...{RESET}")
    for proc in running_procs:
        if proc.poll() is None:   # still running
            proc.terminate()
    # Give them a moment; force-kill anything still alive
    time.sleep(2)
    for proc in running_procs:
        if proc.poll() is None:
            proc.kill()
    print(f"{BOLD}[launcher] All processes stopped.{RESET}")

if __name__ == "__main__":
    print(f"\n{BOLD}=== Smart Office Launcher ==={RESET}")
    print("Starting all components. Open http://localhost:5000 once Flask is ready.")
    print("Press Ctrl+C to stop everything.\n")

    try:
        start_processes()
        # Keep the launcher alive while subprocesses run
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        shutdown()

        "name":   "MQTT→DB (mqtt_to_db)",
        "cmd":    [PYTHON, "mqtt_to_db.py"],
        "cwd":    os.path.join(ROOT, "backend"),
        "color":  "\033[92m",   # green
    },
    {
        "name":   "Flask (app)",
        "cmd":    [PYTHON, "app.py"],
        "cwd":    HERE,
        "color":  "\033[93m",   # yellow
    },
]

RESET = "\033[0m"
RED   = "\033[91m"
BOLD  = "\033[1m"

running_procs = []

def stream_output(proc, name, color):
    """Reads stdout/stderr from a subprocess and prints it with a label."""
    for line in iter(proc.stdout.readline, b""):
        text = line.decode(errors="replace").rstrip()
        if text:
            print(f"{color}[{name}]{RESET} {text}")
    # If the process ends unexpectedly, flag it
    if proc.poll() is not None and proc.returncode != 0:
        print(f"{RED}[{name}] exited with code {proc.returncode}{RESET}")

def start_processes():
    for p in PROCESSES:
        if not os.path.isdir(p["cwd"]):
            print(f"{RED}[launcher] Directory not found: {p['cwd']} — skipping {p['name']}{RESET}")
            continue

        print(f"{BOLD}[launcher] Starting {p['name']}...{RESET}")

        proc = subprocess.Popen(
            p["cmd"],
            cwd=p["cwd"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,   # merge stderr into stdout
        )

        running_procs.append(proc)

        # Each process gets its own thread so their output doesn't block each other
        t = threading.Thread(
            target=stream_output,
            args=(proc, p["name"], p["color"]),
            daemon=True,
        )
        t.start()

        # Small delay so startup messages don't all print at once
        time.sleep(1.5)

def shutdown():
    print(f"\n{BOLD}[launcher] Shutting down...{RESET}")
    for proc in running_procs:
        if proc.poll() is None:   # still running
            proc.terminate()
    # Give them a moment; force-kill anything still alive
    time.sleep(2)
    for proc in running_procs:
        if proc.poll() is None:
            proc.kill()
    print(f"{BOLD}[launcher] All processes stopped.{RESET}")

if __name__ == "__main__":
    print(f"\n{BOLD}=== Smart Office Launcher ==={RESET}")
    print("Starting all components. Open http://localhost:5000 once Flask is ready.")
    print("Press Ctrl+C to stop everything.\n")

    try:
        start_processes()
        # Keep the launcher alive while subprocesses run
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        shutdown()
