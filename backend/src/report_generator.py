from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib import colors


def generate_pdf_report(output_path, company_name, leaderboard, analytics):
    styles = getSampleStyleSheet()
    style = styles["Normal"]
    heading = styles["Heading1"]

    doc = SimpleDocTemplate(output_path)
    elements = []

    elements.append(Paragraph(
        f"AI Placement Intelligence Report — {company_name}",
        heading
    ))
    elements.append(Spacer(1, 0.2 * inch))

    # Analytics
    elements.append(Paragraph(
        f"Total Candidates: {analytics['total_candidates']}",
        style
    ))
    elements.append(Paragraph(
        f"Tier 1 Candidates: {analytics['tier1_count']}",
        style
    ))
    elements.append(Paragraph(
        f"Average Readiness: {analytics['avg_readiness']}%",
        style
    ))
    elements.append(Paragraph(
        f"Top Role Cluster: {analytics['top_role_cluster']}",
        style
    ))
    elements.append(Paragraph(
        f"Top Skill Gaps: {', '.join(analytics['top_gaps'])}",
        style
    ))

    elements.append(Spacer(1, 0.3 * inch))

    # Top leaderboard
    table_data = [["Candidate", "Fit", "Readiness"]]

    for candidate in leaderboard[:10]:
        table_data.append([
            candidate["name"],
            f"{candidate['fit_score']}%",
            f"{candidate['readiness']}%"
        ])

    table = Table(table_data)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 1, colors.black)
    ]))

    elements.append(table)

    doc.build(elements)