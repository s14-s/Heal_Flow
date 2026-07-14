import json
import os

MEMORY_FILE = "memory.json"


def save_element(element):

    data = {
        "tag": element.tag,
        "text": element.text,
        "id": element.element_id,
        "class": element.class_name,
        "name": element.name,
        "placeholder": element.placeholder,
        "type": element.element_type
    }

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_element():

    if not os.path.exists(MEMORY_FILE):
        return None

    with open(MEMORY_FILE, "r") as f:
        return json.load(f)