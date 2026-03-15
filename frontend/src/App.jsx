import { useState } from "react"
import { createDocument, getDocument } from "./api"

function App() {

  const [form, setForm] = useState({
    nombre: "",
    apellido: "",
    edad: "",
    telefono: "",
    correo: ""
  })

  const [code, setCode] = useState("")

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value
    })
  }

  const handleSubmit = async () => {

    const res = await createDocument(form)

    if (res.success) {
      setCode(res.document_code)
    }
  }

  const downloadPDF = async () => {

    const res = await getDocument(code)

    const link = document.createElement("a")

    link.href = "data:application/pdf;base64," + res.document_b64

    link.download = `${code}.pdf`
    
    link.click()
  }

  return (

  <div className="container">

    <h2>Chelita PDF Generator</h2>

    <form>

      <input name="nombre" placeholder="Nombre" onChange={handleChange}/>
      <input name="apellido" placeholder="Apellido" onChange={handleChange}/>
      <input name="edad" placeholder="Edad" onChange={handleChange}/>
      <input name="telefono" placeholder="Teléfono" onChange={handleChange}/>
      <input name="correo" placeholder="Correo" onChange={handleChange}/>

      <button type="button" onClick={handleSubmit}>
        Generar PDF
      </button>

    </form>

    {code && (
      <div className="code-box">

        <h3>Código generado</h3>
        <p>{code}</p>

        <button onClick={downloadPDF}>
          Descargar PDF
        </button>

      </div>
    )}

  </div>
  )
}

export default App