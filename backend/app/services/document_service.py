import base64
from app.utils.code_generator import generate_code
from app.services.pdf_service import generate_pdf
from app.storage.memory_storage import save_document, get_document

def create_document(data):
    code = generate_code()
    pdf_path = generate_pdf(data, code)
    save_document(code, pdf_path)
    return code

def get_document_base64(code):
    path = get_document(code)
    if not path:
        return None

    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()