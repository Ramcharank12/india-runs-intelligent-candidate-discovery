import json
from pprint import pprint

TARGET_ID = "CAND_0018499"

with open("data/candidates.jsonl", "r", encoding="utf-8") as file:

    for line in file:

        candidate = json.loads(line)

        if candidate["candidate_id"] == TARGET_ID:

            pprint(candidate)

            break