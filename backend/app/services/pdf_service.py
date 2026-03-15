from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from pathlib import Path

# Obtener la raíz del proyecto
BASE_DIR = Path(__file__).resolve().parents[2]

# Carpeta donde se guardarán los PDFs
DOCUMENTS_DIR = BASE_DIR / "documents"

DOCUMENTS_DIR.mkdir(exist_ok=True)


def generate_pdf(data, code):

    path = DOCUMENTS_DIR / f"{code}.pdf"

    c = canvas.Canvas(str(path), pagesize=letter)

    width, height = letter

    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width / 2, 750, "Chelita Software - Fullstack Test")

    c.setFont("Helvetica", 12)

    start_y = 680
    spacing = 30

    c.drawString(120, start_y, f"Nombre: {data.nombre}")
    c.drawString(120, start_y - spacing, f"Apellido: {data.apellido}")
    c.drawString(120, start_y - spacing * 2, f"Edad: {data.edad}")
    c.drawString(120, start_y - spacing * 3, f"Telefono: {data.telefono}")
    c.drawString(120, start_y - spacing * 4, f"Correo: {data.correo}")

    c.save()

    return str(path)