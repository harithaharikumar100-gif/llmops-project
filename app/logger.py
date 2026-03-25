from datetime import datetime
import json


def log_interaction(query, response):
    log = {
        "query": query,
        "response": response,
        "timestamp": str(datetime.now())
    }

    with open("logs.json", "a") as f:
        f.write(json.dumps(log) + "\n")