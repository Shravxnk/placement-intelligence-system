from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")


IMPORTANT_SKILLS = [
    "python", "machine learning", "nlp",
    "sql", "android", "data science",
    "flask", "deep learning"
]


def semantic_score(resume_text, jd_text):
    resume_embedding = model.encode(resume_text)
    jd_embedding = model.encode(jd_text)

    similarity = cosine_similarity(
        [resume_embedding],
        [jd_embedding]
    )[0][0]

    return similarity * 100


def skill_match_score(resume_text, jd_text):
    resume_lower = resume_text.lower()
    jd_lower = jd_text.lower()

    matched = 0
    total = 0

    for skill in IMPORTANT_SKILLS:
        if skill in jd_lower:
            total += 1
            if skill in resume_lower:
                matched += 1

    if total == 0:
        return 50

    return (matched / total) * 100


def calculate_company_fit(resume_text, jd_text):
    sem_score = semantic_score(resume_text, jd_text)
    skill_score = skill_match_score(resume_text, jd_text)

    final_score = (0.7 * sem_score) + (0.3 * skill_score)

    return round(final_score, 2)