import json

def load_user_data():
    with open("traceback_data.json", "r") as f:
        data = f.read()
        return json.loads(data)
