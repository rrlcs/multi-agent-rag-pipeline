import json
from datetime import datetime

def log_event(data):
    with open("logs.jsonl", "a") as f:
        data["timestamp"] = str(datetime.now())
        f.write(json.dumps(data) + "\n")