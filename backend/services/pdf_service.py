from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

import os
from datetime import datetime


def generate_pdf_report(
        patient_name,
        patient_age,
        disease,
        confidence,
        original_image,
        heatmap_image):

    os.makedirs(
        "reports",
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    pdf_path = f"reports/report_{timestamp}.pdf"

    document = SimpleDocTemplate(
        pdf_path
    )

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "Medical Image Analysis Report",
        styles["Title"]
    )

    content.append(title)

    content.append(
        Spacer(1, 20)
    )

    patient_details = f"""
    <b>Patient Name:</b> {patient_name}<br/>
    <b>Patient Age:</b> {patient_age}<br/>
    <b>Generated On:</b> {datetime.now()}<br/>
    """

    content.append(
        Paragraph(
            patient_details,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    diagnosis = f"""
    <b>Prediction:</b> {disease}<br/>
    <b>Confidence:</b> {confidence}%<br/>
    """

    content.append(
        Paragraph(
            diagnosis,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            "Original X-Ray",
            styles["Heading2"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    if os.path.exists(original_image):

        content.append(
            Image(
                original_image,
                width=300,
                height=300
            )
        )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            "Grad-CAM Heatmap",
            styles["Heading2"]
        )
    )

    content.append(
        Spacer(1, 10)
    )

    if os.path.exists(heatmap_image):

        content.append(
            Image(
                heatmap_image,
                width=300,
                height=300
            )
        )

    content.append(
        PageBreak()
    )

    content.append(
        Paragraph(
            "Doctor Remarks",
            styles["Heading2"]
        )
    )

    content.append(
        Spacer(1, 40)
    )

    content.append(
        Paragraph(
            "____________________________",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            "Doctor Signature",
            styles["BodyText"]
        )
    )

    document.build(
        content
    )

    return pdf_path