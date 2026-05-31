import json
import os
import uuid


DATA_FILE = os.path.expanduser("~/.saltwater.json")


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"tanks": [], "tests": []}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {"tanks": [], "tests": []}


def save_data(data):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def generate_id():
    return str(uuid.uuid4())[:8]


def get_tank(tank_id):
    data = load_data()
    for tank in data["tanks"]:
        if tank["id"] == tank_id:
            return tank
    return None


def list_tanks():
    data = load_data()
    return data["tanks"]


def add_tank(tank):
    data = load_data()
    data["tanks"].append(tank)
    save_data(data)
    return tank["id"]


def add_test(test):
    data = load_data()
    data["tests"].append(test)
    save_data(data)


def get_tank_tests(tank_id):
    data = load_data()
    tests = [t for t in data["tests"] if t["tank_id"] == tank_id]
    tests.sort(key=lambda x: x["date"], reverse=True)
    return tests
