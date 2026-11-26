from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }



# if __name__ == "__main__":
    # data = read_json("./data/data.json")
    # print(data["menu"]["id"])