from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from datetime import datetime


def generate_bill_pdf(
    pdf_path: str,
    bill_id: int,
    patient_name: str,
    email: str,
    phone: str,
    items_dict: dict,
    total_amount: float,
    last_appt_info: tuple | None,
    next_appt_date: str,
):
    """
    Creates a neat A4 invoice PDF.
    EXACT SAME layout and logic as Tkinter version.
    """

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
    )

    styles = getSampleStyleSheet()
    elements = []

    # ---------- HEADER ----------
    elements.append(Paragraph("<b>Smart Health Assistant</b>", styles["Title"]))
    elements.append(
        Paragraph(
            "Email: support@smarthealth.example | Phone: +91-90000-00000",
            styles["Normal"],
        )
    )
    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(f"<b>Invoice / Bill #{bill_id}</b>", styles["Heading2"])
    )
    elements.append(
        Paragraph(
            datetime.now().strftime("Date: %Y-%m-%d %H:%M:%S"),
            styles["Normal"],
        )
    )
    elements.append(Spacer(1, 6))

    # ---------- PATIENT DETAILS ----------
    patient_info = [
        f"<b>Patient Name:</b> {patient_name}",
        f"<b>Email:</b> {email or 'NA'}",
        f"<b>Phone:</b> {phone or 'NA'}",
    ]
    elements.append(
        Paragraph("<br/>".join(patient_info), styles["Normal"])
    )
    elements.append(Spacer(1, 8))

    # ---------- BILL ITEMS TABLE ----------
    table_data = [["Item", "Price (Rs)"]]

    for item, price in items_dict.items():
        table_data.append([item, f"{float(price):.2f}"])

    table_data.append(["", ""])
    table_data.append(["Total", f"Rs. {float(total_amount):.2f}"])

    table = Table(
        table_data,
        colWidths=[110 * mm, 50 * mm],
        hAlign="LEFT",
    )

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("GRID", (0, 0), (-1, -3), 0.25, colors.grey),
                ("ALIGN", (1, 1), (1, -1), "RIGHT"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
                ("TOPPADDING", (0, 0), (-1, 0), 8),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
            ]
        )
    )

    elements.append(table)
    elements.append(Spacer(1, 10))

    # ---------- APPOINTMENT SUMMARY ----------
    elements.append(
        Paragraph("<b>Appointment Summary</b>", styles["Heading3"])
    )

    if last_appt_info:
        elements.append(
            Paragraph(
                f"Last Appointment: {last_appt_info[0]} on {last_appt_info[1]}",
                styles["Normal"],
            )
        )
    else:
        elements.append(
            Paragraph(
                "No previous appointment found in system.",
                styles["Normal"],
            )
        )

    elements.append(
        Paragraph(
            f"Suggested Next Follow-up: {next_appt_date}",
            styles["Normal"],
        )
    )
    elements.append(Spacer(1, 12))

    # ---------- FOOTER / DISCLAIMER ----------
    elements.append(
        Paragraph(
            "This is a system-generated invoice. Prices include standard charges. "
            "For queries, contact the hospital desk or reply to this email.",
            styles["Italic"],
        )
    )

    # ---------- BUILD PDF ----------
    doc.build(elements)

    return pdf_path
