
from semantic_matcher import calculate_semantic_similarity


def calculate_hybrid_score(resume_text, job_description, existing_result):

    # 1. TF-IDF score
    tfidf_score = float(existing_result["similarity"])

    # 2. Semantic similarity score
    semantic_result = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    if semantic_result["message"] != "Semantic similarity calculated successfully.":
        raise ValueError(semantic_result["message"])

    semantic_score = float(semantic_result["score"])

    # 3. Skill matching score
    skill_score = float(existing_result["skill_score"])

    # 4. Combined hybrid score
    hybrid_score = (
        (tfidf_score * 0.30) +
        (semantic_score * 0.40) +
        (skill_score * 0.30)
    )

    return {
        "tfidf_score": round(tfidf_score, 2),
        "semantic_score": round(semantic_score, 2),
        "skill_score": round(skill_score, 2),
        "hybrid_score": round(hybrid_score, 2)
    }
