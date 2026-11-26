from utils.json_reader import read_json


if __name__ == "__main__":
    data = read_json("../data/data.json")
    print(data["menu"]["id"])