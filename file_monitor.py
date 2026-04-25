import time
import os
from watchdog.observers import Observer
from monitor.event_handler import FileEventHandler

def start_monitoring():
    # ✅ Get absolute path to project folder
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # ✅ This is where you define the folder to monitor
    path = os.path.join(BASE_DIR, "watched_folder")

    print("Monitoring folder:", path)

    # ❌ If folder doesn't exist → show error
    if not os.path.exists(path):
        print("ERROR: watched_folder does not exist!")
        return

    # ✅ Setup observer
    event_handler = FileEventHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)

    observer.start()
    print("Observer started successfully...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping monitor...")
        observer.stop()

    observer.join()