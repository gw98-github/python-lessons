import json

def read_json(file_path):
    with open(file_path, "r") as file:
        data = json.load(file)

    return data

def write_to_json(file_path, body):
    with open(file_path, "w") as file:
        json.dump(body,file, indent=4)

    return body