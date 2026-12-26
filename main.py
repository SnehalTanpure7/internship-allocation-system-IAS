
import subprocess
import sys
import os
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

env = os.environ.copy()
env["PYTHONPATH"] = str(BASE_DIR) + os.pathsep + env.get("PYTHONPATH", "")

modules = [
    ("Company", "company/app.py"),
    ("Department", "department/app.py"),
    ("Student", "student/app.py"),
    ("Common Dashboard", "app.py")
]

processes = []

try:
    for name, file in modules:
        print(f"Starting {name}...")

        process = subprocess.Popen(
            [sys.executable, str(BASE_DIR / file)],
            cwd=str(BASE_DIR),
            env=env
        )

        processes.append(process)
        time.sleep(2)

    print("\nAll IAS modules started!")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopping all modules...")

finally:
    for process in processes:
        if process.poll() is None:
            process.terminate()

    for process in processes:
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()

    print("All modules stopped.")
