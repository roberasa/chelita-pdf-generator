from pydantic import BaseModel, EmailStr

class DocumentRequest(BaseModel):
    nombre: str
    apellido: str
    edad: str
    telefono: str
    correo: EmailStr