import io
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak


def generate_scorecard_pdf(scorecard: dict) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    title = ParagraphStyle("Title2", parent=styles["Title"], alignment=TA_CENTER, textColor=colors.HexColor("#14213D"), fontSize=20)
    heading = ParagraphStyle("Heading", parent=styles["Heading2"], textColor=colors.HexColor("#635BFF"), spaceAfter=8)

    story = [Paragraph("InterviewAI - Interview Scorecard", title), Spacer(1, 12)]
    candidate = scorecard["candidate"]
    info = [
        ["Candidate", candidate["name"]], ["Applied Role", candidate["role"]],
        ["Interview Date", candidate["date"]], ["Mode", candidate["mode"]],
        ["Questions", str(candidate["total_questions"])], ["Overall Score", f"{scorecard['overall_score']:.1f} / 100"],
    ]
    table = Table(info, colWidths=[1.6 * inch, 4.8 * inch])
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EEF2FF")), ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#CBD5E1")), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("PADDING", (0, 0), (-1, -1), 7)]))
    story += [table, Spacer(1, 16), Paragraph("Category Scores", heading)]

    categories = [["Category", "Score"]]
    categories.extend([[name, f"{value:.1f} / 100"] for name, value in scorecard["categories"].items()])
    cat_table = Table(categories, colWidths=[4.4 * inch, 2 * inch])
    cat_table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#14213D")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white), ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#CBD5E1")), ("PADDING", (0, 0), (-1, -1), 7)]))
    story += [cat_table, Spacer(1, 16), Paragraph("Final Feedback", heading), Paragraph(scorecard["summary"], styles["BodyText"])]

    story += [Spacer(1, 12), Paragraph("Strengths", heading)]
    story += [Paragraph(f"• {item}", styles["BodyText"]) for item in scorecard["strengths"]]
    story += [Spacer(1, 8), Paragraph("Areas for Improvement", heading)]
    story += [Paragraph(f"• {item}", styles["BodyText"]) for item in scorecard["weaknesses"]]

    story += [PageBreak(), Paragraph("Individual Question Analysis", heading)]
    for i, answer in enumerate(scorecard["answers"], 1):
        ev = answer["evaluation"]
        story += [
            Paragraph(f"Question {i}: {answer['question']}", styles["Heading3"]),
            Paragraph(f"<b>Candidate answer:</b> {answer['answer']}", styles["BodyText"]),
            Paragraph(f"<b>Evaluation score:</b> {ev.get('average_10', 0):.1f} / 10", styles["BodyText"]),
            Paragraph(f"<b>What was done well:</b> {', '.join(ev.get('positive_observations', []) or ['Not identified'])}", styles["BodyText"]),
            Paragraph(f"<b>What was missing:</b> {', '.join(ev.get('missing_concepts', []) or ['None identified'])}", styles["BodyText"]),
            Paragraph(f"<b>Suggested approach:</b> {ev.get('suggested_better_approach', '')}", styles["BodyText"]),
            Spacer(1, 10),
        ]

    story += [Paragraph("Personalized Improvement Plan", heading)]
    for label, items in (("Skills to improve", scorecard["skills_to_improve"]), ("Topics to study", scorecard["topics_to_study"]), ("Practice questions", scorecard["recommended_practice_questions"]), ("Next interview suggestions", scorecard["next_interview_suggestions"])):
        story += [Paragraph(label, styles["Heading3"])]
        story += [Paragraph(f"• {item}", styles["BodyText"]) for item in items]

    story += [Spacer(1, 14), Paragraph("AI-generated practice assessment — not a guaranteed hiring decision.", styles["Italic"])]
    doc.build(story)
    return buffer.getvalue()
