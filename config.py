import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

WATCHED_DIRECTORIES = [os.path.join(BASE_DIR, "watched_folder")]

ACTIVITY_LOG = os.path.join(BASE_DIR, "logs", "activity.log")
ALERT_LOG = os.path.join(BASE_DIR, "logs", "alerts.log")