# Define allowed files or users (simple version)

AUTHORIZED_FILES = ["allowed.txt"]

def is_authorized(file_path):
    file_name = file_path.split("\\")[-1]
    return file_name in AUTHORIZED_FILES