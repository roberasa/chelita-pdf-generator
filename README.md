# Chelita PDF Generator

Proyecto fullstack que permite generar un PDF a partir de datos enviados por un formulario.

El sistema genera un documento PDF, lo almacena en el servidor y devuelve un **código único de 10 caracteres** que permite recuperar el documento posteriormente en **Base64**.

---

# Tecnologías utilizadas

### Backend

* Python
* FastAPI
* ReportLab

### Frontend

* React (Vite)

### Otros

* Base64 para transferencia de archivos
* Arquitectura modular (routers, services, utils)

---

# Estructura del proyecto

```
chelita-pdf-generator
│
├── backend
│   ├── app
│   │   ├── routers
│   │   ├── services
│   │   ├── models
│   │   ├── utils
│   │   └── storage
│   │
│   ├── documents
│   └── requirements.txt
│
├── frontend
│
└── README.md
```

---

# Requisitos

Antes de ejecutar el proyecto necesitas tener instalado:

* Python 3.10+
* Node.js 20+
* npm

---

# Ejecutar el backend

Entrar a la carpeta backend:

```
cd backend
```

Crear entorno virtual:

```
python -m venv venv
```

Activar entorno virtual (Windows):

```
venv\Scripts\activate
```

Instalar dependencias:

```
pip install -r requirements.txt
```

Ejecutar el servidor:

```
python -m uvicorn app.main:app --reload
```

El backend estará disponible en:

```
http://localhost:8000
```

Documentación automática:

```
http://localhost:8000/docs
```

---

# Ejecutar el frontend

Abrir otra terminal y entrar a:

```
cd frontend
```

Instalar dependencias:

```
npm install
```

Ejecutar la aplicación:

```
npm run dev
```

El frontend estará disponible en:

```
http://localhost:5173
```

---

# Flujo de funcionamiento

1. El usuario llena el formulario en el frontend.
2. El frontend envía los datos al endpoint:

```
POST /create
```

3. El backend genera un PDF con los datos recibidos.
4. El sistema devuelve un código único que identifica el documento.
5. Con ese código se puede consultar el endpoint:

```
GET /document/{code}
```

6. El backend devuelve el documento en **Base64**.
7. El frontend convierte el Base64 en archivo y permite descargar el PDF.

---

# Ejemplo de respuesta del API

Endpoint:

```
GET /document/{code}
```

Respuesta:

```json
{
  "success": true,
  "document_b64": "JVBERi0xLjQK..."
}
```

---

# Mejoras futuras

* Persistencia en base de datos (PostgreSQL)
* Almacenamiento de documentos en AWS S3
* Autenticación de usuarios
* Generación asíncrona de PDFs
