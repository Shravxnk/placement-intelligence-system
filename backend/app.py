from flask import Flask, render_template, request
from collections import Counter
import os
from flask import send_file
from src.parser import load_all_resumes
from src.scorer import calculate_company_fit
from src.explainer import (
    calculate_readiness,
    generate_overview,
    generate_gaps,
    recommend_roles
)
from src.report_generator import generate_pdf_report

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

@app.route("/resume/<filename>")
def open_resume(filename):
    base_dir = os.path.dirname(__file__)
    path = os.path.join(
        base_dir,
        "data",
        "resumes",
        f"{filename}.pdf"
    )

    return send_file(path)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    company_name = request.form["company_name"]
    job_description = request.form["job_description"]

    resumes = load_all_resumes()
    leaderboard = []

    for resume in resumes:
        fit_score = calculate_company_fit(
            resume["text"],
            job_description
        )

        readiness = calculate_readiness(resume["text"])
        overview = generate_overview(
    resume["text"],
    resume["sections"]
) 
        gaps = generate_gaps(resume["text"])
        roles = recommend_roles(resume["text"])

        leaderboard.append({
            "name": resume["filename"].replace(".pdf", ""),
            "fit_score": fit_score,
            "readiness": readiness,
            "overview": overview,
            "gaps": gaps,
            "roles": roles
        })

    leaderboard = sorted(
        leaderboard,
        key=lambda x: x["fit_score"],
        reverse=True
    )

    # =========================
    # Cohort Analytics
    # =========================
    total_candidates = len(leaderboard)

    tier1_count = len([
        c for c in leaderboard if c["fit_score"] >= 85
    ])

    avg_readiness = round(
        sum(c["readiness"] for c in leaderboard) / total_candidates,
        2
    ) if total_candidates else 0

    gap_counter = Counter()
    role_counter = Counter()

    for candidate in leaderboard:
        gap_counter.update(candidate["gaps"])
        role_counter.update(candidate["roles"])

    top_gaps = [gap for gap, _ in gap_counter.most_common(3)]

    top_role_cluster = (
        role_counter.most_common(1)[0][0]
        if role_counter else "N/A"
    )

    role_distribution = dict(role_counter.most_common())

    return render_template(
        "results.html",
        company_name=company_name,
        leaderboard=leaderboard,
        total_candidates=total_candidates,
        tier1_count=tier1_count,
        avg_readiness=avg_readiness,
        top_gaps=top_gaps,
        top_role_cluster=top_role_cluster,
        role_distribution=role_distribution
    )


@app.route("/export-report")
def export_report():
    resumes = load_all_resumes()

    leaderboard = []

    for resume in resumes:
        leaderboard.append({
            "name": resume["filename"].replace(".pdf", ""),
            "fit_score": 85,
            "readiness": 80
        })

    analytics = {
        "total_candidates": len(leaderboard),
        "tier1_count": 5,
        "avg_readiness": 82,
        "top_role_cluster": "AI / Data",
        "top_gaps": [
            "SQL Certification (+12%)",
            "Industry Internship (+10%)",
            "Deployment Project (+8%)"
        ]
    }

    output_path = "outputs/placement_report.pdf"

    generate_pdf_report(
        output_path,
        "Executive Placement Report",
        leaderboard,
        analytics
    )

    return f"✅ PDF report generated successfully at {output_path}"


if __name__ == "__main__":
    app.run(debug=True)