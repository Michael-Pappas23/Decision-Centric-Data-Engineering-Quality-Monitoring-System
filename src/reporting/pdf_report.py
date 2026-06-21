from pathlib import Path
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf_report(
    completeness_score,
    accuracy_score,
    consistency_score,
    timeliness_score,
    ddrs_score,
    dcs_score
):

    project_root = Path(__file__).resolve().parents[2]

    pdf_path = (
        project_root
        / "outputs"
        / "Executive_Report.pdf"
    )

    doc = SimpleDocTemplate(
        str(pdf_path)
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Decision-Centric Data Engineering Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            f"Completeness: {round(completeness_score,2)}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Accuracy: {round(accuracy_score,2)}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Consistency: {round(consistency_score,2)}%",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Timeliness: {round(timeliness_score,2)}%",
            styles["Normal"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            f"DDRS Risk Score: {round(ddrs_score,2)}",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph(
            f"Decision Confidence Score: {round(dcs_score,2)}",
            styles["Heading2"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    if ddrs_score < 20:
        risk = "LOW"

    elif ddrs_score < 40:
        risk = "MEDIUM"

    else:
        risk = "HIGH"

    content.append(
        Paragraph(
            f"Risk Level: {risk}",
            styles["Heading1"]
        )
    )

    doc.build(content)

    print(
        f"\nPDF Report Generated:"
        f"\n{pdf_path}"
    )