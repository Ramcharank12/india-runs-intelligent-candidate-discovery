import json

from scorer import calculate_score


def load_candidates(path):

    candidates = []

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:
            candidates.append(
                json.loads(line)
            )

    return candidates


if __name__ == "__main__":

    candidates = load_candidates(
        "data/candidates.jsonl"
    )

    scored_candidates = []

    for candidate in candidates:

        score = calculate_score(
            candidate
        )

        scored_candidates.append(
            (
                candidate["candidate_id"],
                score
            )
        )

    scored_candidates.sort(
        key=lambda x: x[1],
        reverse=True
    )

    print("\nTOP 10\n")

    for rank, item in enumerate(
        scored_candidates[:10],
        start=1
    ):
        print(rank, item)