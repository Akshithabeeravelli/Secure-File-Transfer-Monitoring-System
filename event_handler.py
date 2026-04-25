from watchdog.events import FileSystemEventHandler
from core.logger import log_event
from core.alert import generate_alert
from core.authorization import is_authorized
from core.integrity import get_file_hash
import time

file_hashes = {}
last_event_time = {}

def should_process(file_path):
    now = time.time()
    if file_path not in last_event_time:
        last_event_time[file_path] = now
        return True

    if now - last_event_time[file_path] > 1:
        last_event_time[file_path] = now
        return True

    return False


class FileEventHandler(FileSystemEventHandler):

    def process(self, event, event_type):
        file_path = event.src_path

        if not should_process(file_path):
            return

        log_event(f"{event_type}: {file_path}")

        if not is_authorized(file_path):
            generate_alert(f"Unauthorized access: {file_path}")

        current_hash = get_file_hash(file_path)

        if file_path in file_hashes:
            if file_hashes[file_path] != current_hash:
                generate_alert(f"File modified: {file_path}")

        file_hashes[file_path] = current_hash

    def on_created(self, event):
        self.process(event, "CREATED")

    def on_modified(self, event):
        self.process(event, "MODIFIED")

    def on_deleted(self, event):
        self.process(event, "DELETED")