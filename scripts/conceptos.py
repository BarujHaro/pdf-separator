import pdfplumber
import re
# ---------- FORMATO 0 ----------
def extraer_conceptos_formato0(ruta_pdf):
    conceptos=[]

    def extraer_concepto(texto):
        lineas = [l.strip() for l in texto.split("\n") if l.strip()]
        # 1 Caso: "Concepto: ALGO"
        for linea in lineas:
            m = re.search(r"concepto:\s*(.+)", linea, re.IGNORECASE)
            if m and m.group(1).strip():
                return m.group(1).strip()

        # 2 Caso: texto ANTES de "Concepto:"
        for i, linea in enumerate(lineas):
            if re.fullmatch(r"concepto:", linea, re.IGNORECASE):
                if i > 0:
                    return lineas[i - 1]

        # 3 Caso: línea sola en mayúsculas (fallback)
        for linea in lineas:
            if linea.isupper() and 3 < len(linea) < 60:
                return linea
        return None
    
    with pdfplumber.open(ruta_pdf) as pdf:
        total_paginas = len(pdf.pages)
        
        for i in range(total_paginas):
            page = pdf.pages[i]
            text = page.extract_text()

            if not text:
                conceptos.append(None)
                continue

            concepto = extraer_concepto(text)

            if concepto:
                concepto = re.sub(r'\s+', ' ', concepto)
                conceptos.append(concepto)
            else:
                conceptos.append(None)
    
    return conceptos


# ---------- FORMATO 1 ----------
def extraer_conceptos_formato1(ruta_pdf):
    conceptos=[]
    with pdfplumber.open(ruta_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text()
            if not texto:
                continue

        match = re.search(
            r"Concepto de pago:\s*([A-ZÁÉÍÓÚÑ\s]+?)\s+Referencia",
            texto
        )
        if match:
            concepto = match.group(1).strip().replace("\n", " ")
            conceptos.append(concepto)
        else:
            conceptos.append(None)

    
    return conceptos

# ---------- FORMATO 2 ----------
def extraer_conceptos_formato2(ruta_pdf):
    conceptos = []

    patron = r"Número de la disposición:\s*(\d+)"

    with pdfplumber.open(ruta_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text()
            if not texto:
                conceptos.append(None)
                continue

            match = re.search(patron, texto)
            conceptos.append(match.group(1) if match else None)

    return conceptos

# ---------- FORMATO 3 ----------
def extraer_conceptos_formato3(ruta_pdf):
    conceptos=[]

    with pdfplumber.open(ruta_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text()

            if not texto:
                continue

            # Primero buscar "Motivo de pago"
            match = re.search(
                r"Motivo de pago:\s*(.*?)\s*Datos de confirmación",
                texto,
                re.IGNORECASE | re.DOTALL
            )

            # Si no existe, buscar "Concepto de pago"
            if not match:
                match = re.search(
                    r"Concepto de pago:\s*(.*?)\s*(?:Datos de confirmación|Referencia|$)",
                    texto,
                    re.IGNORECASE | re.DOTALL
                )


            if match:
                concepto = match.group(1).strip().replace("\n", " ")
                conceptos.append(concepto)
            else:
                conceptos.append(None)

    
    return conceptos


# ---------- SELECTOR GENERAL ----------
def extraer_conceptos_pdf(ruta_pdf, formato):
    if formato == 0:
        return extraer_conceptos_formato0(ruta_pdf)
    elif formato == 1:
        return extraer_conceptos_formato1(ruta_pdf)
    elif formato == 2:
        return extraer_conceptos_formato2(ruta_pdf)
    elif formato == 3:
        return extraer_conceptos_formato3(ruta_pdf)
    else:
        raise ValueError(f"Formato de titulares no soportado: {formato}")


