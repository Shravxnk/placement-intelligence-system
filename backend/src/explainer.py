def calculate_readiness(resume_text):
    text = resume_text.lower()

    score = 50

    if "project" in text:
        score += 10
    if "intern" in text:
        score += 10
    if "leader" in text or "head" in text:
        score += 10
    if "certification" in text or "certified" in text:
        score += 10
    if "python" in text or "machine learning" in text:
        score += 10

    return min(score, 100)


import re


def generate_overview(resume_text, sections):
    text = resume_text.lower()

    evidence = []
    positioning = []

    # -------- Domain inference --------
    if "machine learning" in text or "deep learning" in text:
        evidence.append("solid machine learning depth")
        positioning.append("AI/Data roles")

    if "nlp" in text or "semantic" in text:
        evidence.append("hands-on NLP and semantic intelligence work")
        positioning.append("Applied AI roles")

    if "android" in text or "kotlin" in text:
        evidence.append("strong mobile application development exposure")
        positioning.append("Android/Product Engineering")

    if "flask" in text or "fastapi" in text or "backend" in text:
        evidence.append("backend system and API development capability")
        positioning.append("Backend roles")

    if "docker" in text or "deployment" in text:
        evidence.append("deployment-oriented engineering maturity")
        positioning.append("Platform/DevOps roles")

    # -------- Project depth --------
    if sections["project_count"] >= 3:
        evidence.append(
            f"strong project depth with {sections['project_count']} project signals"
        )
    elif sections["project_count"] >= 1:
        evidence.append(
            f"{sections['project_count']} visible project signals"
        )

    # -------- Internship maturity --------
    if sections["internship_count"] >= 2:
        evidence.append(
            f"{sections['internship_count']} internship experiences showing industry readiness"
        )
    elif sections["internship_count"] == 1:
        evidence.append("early internship exposure")

    # -------- Leadership --------
    if sections["leadership"]:
        evidence.append("leadership and ownership exposure")

    # -------- Certifications --------
    if sections["certifications"]:
        evidence.append("visible certification-backed upskilling")

    # -------- fallback --------
    if not evidence:
        return (
            "The profile reflects a developing candidate with foundational technical exposure, "
            "with stronger differentiation likely through deeper projects and internship evidence."
        )

    # -------- dynamic sentence construction --------
    sentence_1 = (
        "This profile stands out for "
        + ", ".join(evidence[:3])
        + "."
    )

    if positioning:
        sentence_2 = (
            "The strongest inferred fit appears to be in "
            + ", ".join(list(set(positioning))[:2])
            + "."
        )
    else:
        sentence_2 = (
            "The candidate shows balanced cross-functional placement potential."
        )

    return sentence_1 + " " + sentence_2

    if best_fit:
        summary += (
            "Profile appears highly suitable for "
            + ", ".join(list(set(best_fit))[:2])
            + "."
        )

    return summary


def generate_gaps(resume_text):
    text = resume_text.lower()

    impact_gaps = []

    if "sql" not in text:
        impact_gaps.append("SQL Certification (+12%)")

    if "intern" not in text:
        impact_gaps.append("Industry Internship (+10%)")

    if "deployment" not in text and "flask" not in text:
        impact_gaps.append("Deployment Project (+8%)")

    if "lead" not in text and "head" not in text:
        impact_gaps.append("Leadership Exposure (+7%)")

    if "certification" not in text:
        impact_gaps.append("Industry Certification (+6%)")

    return impact_gaps[:3]


def recommend_roles(resume_text):
    text = resume_text.lower()

    roles = []

    if "machine learning" in text or "data science" in text:
        roles.append("AI / Data")
    if "android" in text:
        roles.append("Android Dev")
    if "flask" in text or "backend" in text:
        roles.append("Backend")
    if "marketing" in text:
        roles.append("Analytics")

    if not roles:
        roles.append("General SWE")

    return roles