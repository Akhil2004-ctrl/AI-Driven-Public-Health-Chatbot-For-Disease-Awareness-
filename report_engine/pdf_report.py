from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
from datetime import datetime

def generate_pdf(data):
    file_name = f"health_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    file_path = os.path.join(os.getcwd(), file_name)

    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "AI Public Health Report")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 100, f"Condition: {data.get('disease','-')}")
    c.drawString(50, height - 130, f"Risk Level: {data.get('risk','-')}")
    c.drawString(50, height - 160, f"Confidence: {data.get('confidence','-')}%")

    c.drawString(50, height - 200, "Advice:")
    y = height - 230
    for line in data.get("basic_guidance", []):
        c.drawString(60, y, f"- {line}")
        y -= 20

    c.showPage()
    c.save()

    return file_path
