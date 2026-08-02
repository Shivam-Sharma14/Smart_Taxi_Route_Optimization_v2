# ==========================================
# IMPORT LIBRARIES
# ==========================================

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

import tempfile


# ==========================================
# CREATE PDF REPORT
# ==========================================

def create_pdf(result):

    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    )

    pdf = canvas.Canvas(
        temp.name,
        pagesize=letter
    )

    pdf.setFont("Helvetica-Bold", 18)

    pdf.drawString(
        170,
        760,
        "Smart Taxi Route Report"
    )

    pdf.setFont("Helvetica", 12)

    y = 700

    pdf.drawString(
        70,
        y,
        f"Estimated Time : {round(result['predicted_time']/60,2)} Minutes"
    )

    y -= 30

    pdf.drawString(
        70,
        y,
        f"Distance : {result['distance_km']} KM"
    )

    y -= 30

    pdf.drawString(
        70,
        y,
        f"Traffic Score : {result['traffic_score']}"
    )

    y -= 30

    pdf.drawString(
        70,
        y,
        f"Route Quality : {result['route_quality']}"
    )

    pdf.save()

    return temp.name