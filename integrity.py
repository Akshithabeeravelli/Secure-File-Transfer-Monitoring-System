import hashlib

def get_file_hash(file_path):
    try:
        with open(file_path, "rb") as f:
            bytes = f.read()
            return hashlib.md5(bytes).hexdigest()
    except:
        return None