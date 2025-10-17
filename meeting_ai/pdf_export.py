from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def export_to_pdf(text: str, date: str, output_path: str="ata_reuniao.pdf"):
    doc = SimpleDocTemplate(output_path, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph(f"Ata de Reunião - {date}", styles["Title"]))
    story.append(Spacer(1, 12))
    for line in text.split("\n"):
        if not line.strip():
            story.append(Spacer(1, 6))
        else:
            story.append(Paragraph(line, styles["Normal"]))
    doc.build(story)
