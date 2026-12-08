
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load the pre-trained semantic model
model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_semantic_similarity(resume_text, job_description):

    if not resume_text.strip() or not job_description.strip():
        return {
            "score": 0,
            "message": "Resume or job description is empty."
        }

    try:

        # Convert both texts into semantic embeddings
        embeddings = model.encode([
            resume_text,
            job_description
        ])

        # Calculate cosine similarity
        similarity = cosine_similarity(
            [embeddings[0]],
            [embeddings[1]]
        )[0][0]

        # Convert similarity into percentage
        score = round(float(similarity) * 100, 2)

        return {
            "score": score,
            "message": "Semantic similarity calculated successfully."
        }

    except Exception as error:

        return {
            "score": 0,
            "message": str(error)
        }
