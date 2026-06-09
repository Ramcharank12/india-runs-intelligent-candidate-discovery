CRITICAL_SKILLS = {
    "RAG",
    "Embeddings",
    "Milvus",
    "Pinecone",
    "Weaviate",
    "Information Retrieval",
    "Learning to Rank"
}

IMPORTANT_SKILLS = {
    "LangChain",
    "QLoRA",
    "Fine-tuning LLMs",
    "BM25",
    "FAISS",
    "Qdrant",
    "LlamaIndex"
}


def calculate_score(candidate):

    score = 0

    # ---------------------
    # Skill Score
    # ---------------------

    for skill in candidate.get("skills", []):

        name = skill["name"]

        if name in CRITICAL_SKILLS:
            score += 8

        elif name in IMPORTANT_SKILLS:
            score += 4

    # ---------------------
    # Experience Score
    # ---------------------

    years = candidate["profile"].get(
        "years_of_experience",
        0
    )

    if 5 <= years <= 9:
        score += 20

    elif 3 <= years < 5:
        score += 10

    elif years > 12:
        score -= 10

    if years < 4:
        score -= 10

    # ---------------------
    # Title Score
    # ---------------------

    title = candidate["profile"][
        "current_title"
    ].lower()

    good_titles = [
        "ai engineer",
        "machine learning engineer",
        "applied ml engineer",
        "nlp engineer",
        "search engineer",
        "data scientist",
        "ai specialist",
        "ai research engineer",
        "recommendation systems engineer"
    ]

    for good in good_titles:
        if good in title:
            score += 15

    bad_titles = [
        "graphic designer",
        "hr manager",
        "civil engineer",
        "business analyst",
        "content writer",
        "sales executive",
        "accountant",
        "marketing manager",
        "customer support"
    ]

    for bad in bad_titles:
        if bad in title:
            score -= 40

    # ---------------------
    # Redrob Signals
    # ---------------------

    signals = candidate.get(
        "redrob_signals",
        {}
    )

    if signals.get("open_to_work_flag"):
        score += 3

    score += (
        signals.get(
            "profile_completeness_score",
            0
        ) / 100
    ) * 5

    score += (
        signals.get(
            "github_activity_score",
            0
        ) / 100
    ) * 10

    score += (
        signals.get(
            "interview_completion_rate",
            0
        )
    ) * 5

    if signals.get(
        "willing_to_relocate"
    ):
        score += 3

    if signals.get(
        "linkedin_connected"
    ):
        score += 2

    notice_period = signals.get(
        "notice_period_days",
        90
    )

    if notice_period <= 30:
        score += 5

    elif notice_period <= 60:
        score += 3

    # ---------------------
    # Career History Score
    # ---------------------

    career_text = ""

    for job in candidate.get(
        "career_history",
        []
    ):

        career_text += (
            job.get(
                "description",
                ""
            ).lower()
            + " "
        )

    career_keywords = [
        "rag",
        "retrieval",
        "embeddings",
        "vector",
        "ranking",
        "faiss",
        "pinecone",
        "weaviate",
        "learning-to-rank",
        "bm25",
        "llm",
        "fine-tuning",
        "recommendation",
        "semantic search",
        "hybrid retrieval"
    ]

    for word in career_keywords:

        if word in career_text:
            score += 3

    return round(score, 2)