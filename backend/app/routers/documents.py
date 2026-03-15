from fastapi import APIRouter, HTTPException
from app.models.document_models import DocumentRequest
from app.services.document_service import create_document, get_document_base64

router = APIRouter()

@router.post("/create")
def create(data: DocumentRequest):
    code = create_document(data)
    return {
        "success": True,
        "document_code": code
    }

@router.get("/document/{code}")
def get_document(code: str):
    document = get_document_base64(code)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    return {
        "success": True,
        "document_b64": document
    }