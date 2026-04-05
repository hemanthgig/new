from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def generate_pdf(sections, filename):
    styles = getSampleStyleSheet()
    story = []

    title = f"DAILY CURRENT AFFAIRS – {datetime.now().strftime('%d-%m-%Y')}"
    story.append(Paragraph(title, styles["Title"]))

    for section, text in sections.items():
        story.append(Paragraph(f"<b>{section}</b>", styles["Heading2"]))
        story.append(Paragraph(text.replace("\n", "<br/>"), styles["BodyText"]))

    doc = SimpleDocTemplate(filename)
    doc.build(story)
