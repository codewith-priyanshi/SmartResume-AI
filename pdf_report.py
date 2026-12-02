
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from io import BytesIO
from xml.sax.saxutils import escape


def generate_pdf_report(
    result,
    improvement_result,
    interview_result,
    strength_analysis=None
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#1F4E79"),
        fontSize=20,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#1F4E79"),
        spaceBefore=14,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    elements = []

    # TITLE

    elements.append(
        Paragraph("SmartResume AI", title_style)
    )

    elements.append(
        Paragraph(
            "Resume Analysis and Job Matching Report",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 15))

    # 1. RESUME EFFECTIVENESS

    elements.append(
        Paragraph("1. Resume Effectiveness", heading_style)
    )

    elements.append(
        Paragraph(
            f"<b>Job Compatibility Score:</b> {result['score']}%",
            normal_style
        )
    )

    elements.append(
        Paragraph(
            f"<b>Text Similarity:</b> {result['similarity']}%",
            normal_style
        )
    )

    elements.append(
        Paragraph(
            f"<b>Skill Match:</b> {result['skill_score']}%",
            normal_style
        )
    )

    # 2. RESUME STRENGTH ANALYSIS

    if strength_analysis:

        elements.append(
            Paragraph(
                "2. Resume Strength Analysis",
                heading_style
            )
        )

        elements.append(
            Paragraph(
                f"<b>Resume Strength Score:</b> "
                f"{strength_analysis['score']}%",
                normal_style
            )
        )

        elements.append(
            Paragraph(
                f"<b>Sections Detected:</b> "
                f"{strength_analysis['completed_sections']}/"
                f"{strength_analysis['total_sections']}",
                normal_style
            )
        )

        elements.append(Spacer(1, 8))

        elements.append(
            Paragraph(
                "<b>Section-wise Analysis:</b>",
                normal_style
            )
        )

        for section, found in strength_analysis["sections"].items():

            status = "Detected" if found else "Missing"

            elements.append(
                Paragraph(
                    f"{escape(section)}: <b>{status}</b>",
                    normal_style
                )
            )

        elements.append(Spacer(1, 8))

        missing_sections = [
            section
            for section, found in strength_analysis["sections"].items()
            if not found
        ]

        elements.append(
            Paragraph(
                "<b>Missing Sections:</b> "
                + (
                    ", ".join(
                        escape(section)
                        for section in missing_sections
                    )
                    if missing_sections
                    else "None"
                ),
                normal_style
            )
        )

    # 3. MATCHED SKILLS

    elements.append(
        Paragraph("3. Matched Skills", heading_style)
    )

    matched = result["matched_skills"]

    elements.append(
        Paragraph(
            ", ".join(escape(str(skill)) for skill in matched)
            if matched else "No matching skills found.",
            normal_style
        )
    )

    # 4. MISSING SKILLS

    elements.append(
        Paragraph("4. Missing Skills", heading_style)
    )

    missing = result["missing_skills"]

    elements.append(
        Paragraph(
            ", ".join(escape(str(skill)) for skill in missing)
            if missing else "No missing skills found.",
            normal_style
        )
    )

    # 5. IMPROVEMENT SUGGESTIONS

    elements.append(
        Paragraph(
            "5. Resume Improvement Suggestions",
            heading_style
        )
    )

    for suggestion in improvement_result["suggestions"]:

        elements.append(
            Paragraph(
                "• " + escape(str(suggestion)),
                normal_style
            )
        )

        elements.append(Spacer(1, 5))

    # 6. TECHNICAL QUESTIONS

    elements.append(
        Paragraph(
            "6. Technical Interview Questions",
            heading_style
        )
    )

    for i, question in enumerate(
        interview_result["technical"], 1
    ):

        elements.append(
            Paragraph(
                f"{i}. {escape(str(question))}",
                normal_style
            )
        )

        elements.append(Spacer(1, 5))

    # 7. HR QUESTIONS

    elements.append(
        Paragraph(
            "7. HR Interview Questions",
            heading_style
        )
    )

    for i, question in enumerate(
        interview_result["hr"], 1
    ):

        elements.append(
            Paragraph(
                f"{i}. {escape(str(question))}",
                normal_style
            )
        )

        elements.append(Spacer(1, 5))

    # FOOTER

    elements.append(Spacer(1, 20))

    elements.append(
        HRFlowable(
            width="100%",
            color=colors.grey
        )
    )

    elements.append(
        Paragraph(
            "Generated by SmartResume AI",
            styles["Italic"]
        )
    )

    doc.build(elements)

    buffer.seek(0)

    return buffer.getvalue()
