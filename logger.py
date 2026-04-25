import datetime
import os

LOG_FILE = "logs.txt"

def log_event(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] {message}"

    with open(LOG_FILE, "a") as file:
        file.write(log_message + "\n")

    print(log_message)  # optional (you can remove later)