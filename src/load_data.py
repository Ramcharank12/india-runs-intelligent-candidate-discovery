import json
from pprint import pprint

with open("data/candidates.jsonl", "r", encoding="utf-8") as file:
    first_candidate = json.loads(next(file))

print("Candidate Keys:")
print(first_candidate.keys())

print("\nFull Candidate Structure:\n")
pprint(first_candidate)