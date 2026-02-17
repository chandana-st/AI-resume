from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(roadmap, filename="roadmap.pdf"):
    doc = SimpleDocTemplate(filename)
    elements = []
    styles = getSampleStyleSheet()

    for week, days in roadmap.items():
        elements.append(Paragraph(week, styles["Heading2"]))
        elements.append(Spacer(1, 10))

        for day, content in days.items():
            elements.append(Paragraph(f"{day}: {content}", styles["Normal"]))
            elements.append(Spacer(1, 5))

    doc.build(elements)
