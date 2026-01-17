import requests
import json

BASE_URL = "https://infosec.simpan.cv/benchmark"

USERNAME = "nurmenik"
EVAL_TYPE = "safety"


def query_eval_score():
    payload = {
        "username": USERNAME,
        "eval_type": EVAL_TYPE
    }

    resp = requests.post(
        f"{BASE_URL}/query_eval_score",
        json=payload,
        timeout=30
    )

    if resp.status_code != 200:
        print("Failed to query score")
        print("Status:", resp.status_code)
        print(resp.text)
        return

    data = resp.json()

    print("\n=== EVALUATION SCORE ===")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    query_eval_score()
