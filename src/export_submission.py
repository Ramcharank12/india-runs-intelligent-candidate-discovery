import json
import csv

from scorer import calculate_score


def load_candidates(file_path):

    candidates = []

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:
            candidates.append(
                json.loads(line)
            )

    return candidates


def generate_reasoning(candidate):

    title = candidate["profile"][
        "current_title"
    ]

    years = candidate["profile"][
        "years_of_experience"
    ]

    skills = [
        skill["name"]
        for skill in candidate.get(
            "skills",
            []
        )[:5]
    ]

    return (
        f"{years} years experience as "
        f"{title}. Strong skills in "
        f"{', '.join(skills)}."
    )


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
                candidate,
                score
            )
        )

    scored_candidates.sort(
        key=lambda x: x[1],
        reverse=True
    )

    top_100 = scored_candidates[:100]

    with open(
        "output/submission.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow([
            "candidate_id",
            "rank",
            "score",
            "reasoning"
        ])

        for rank, (
            candidate,
            score
        ) in enumerate(
            top_100,
            start=1
        ):

            writer.writerow([
                candidate[
                    "candidate_id"
                ],
                rank,
                score,
                generate_reasoning(
                    candidate
                )
            ])

    print(
        "Submission file created:"
    )
    print(
        "output/submission.csv"
    )