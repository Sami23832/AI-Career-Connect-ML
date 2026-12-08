
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_jobs(student_profile, jobs, top_n=5):
    """
    Rank jobs by similarity to a student's profile.
    student_profile: string containing skills, education, interests.
    jobs: list of dictionaries containing job details.
    """

    if not jobs:
        return []

    job_texts = []

    for job in jobs:
        text = " ".join([
            str(job.get("title", "")),
            str(job.get("description", "")),
            str(job.get("required_skills", "")),
            str(job.get("education_required", ""))
        ])
        job_texts.append(text)

    documents = [student_profile] + job_texts

    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(
        matrix[0:1],
        matrix[1:]
    )[0]

    results = []

    for index, job in enumerate(jobs):
        result = job.copy()
        result["match_score"] = round(
            float(similarities[index]) * 100, 2
        )
        results.append(result)

    results.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return results[:top_n]
