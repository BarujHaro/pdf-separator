import pdfplumber
import re
# ---------- FORMATO 0 ----------
def extraer_titulares_formato0(ruta_pdf):

    titulares = []
    def extraer_titular_destino(texto):
        patron1 = r"Datos de destino\s+Titular:\s*([^\n]+)"   # Patrón 1: Formato original (Titular: debajo de Datos de destino)
        patron2 = r"Datos de destino\s+([A-Za-z0-9\s,&]+?)\s+Titular:"       # Patrón 2: Nuevo formato (nombre antes de "Titular:")

        resultado = re.search(patron2, texto, re.IGNORECASE)
        if resultado:
            return resultado.group(1).strip()
        
        resultado = re.search(patron1, texto)
        if resultado:
            return resultado.group(1).strip()
    
        return None
    
    with pdfplumber.open(ruta_pdf) as pdf:
        total_paginas = len(pdf.pages)

        for i in range(total_paginas):
            page = pdf.pages[i]
            text = page.extract_text()

            if not text:
                continue

            titular = extraer_titular_destino(text)

            if titular:
                titular = re.sub(r'\s+', ' ', titular)
                titulares.append(titular)
            else:
                titulares.append(None) 
    return titulares
    
# ---------- FORMATO 1 ----------
def extraer_titulares_formato1(ruta_pdf):
    titulares = []
    patron = (
        r"Titular de la cuenta:\s*"
        r"([A-ZÁÉÍÓÚÑ\s]+?)"
        r"(?=\s+Titular de la cuenta:|\s+Nombre banco destino:)"
    )

    with pdfplumber.open(ruta_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text()
            if not texto:
                titulares.append(None)
                continue

            encontrados = re.findall(patron, texto)

            # BBVA → segundo titular = depósito
            if len(encontrados) >= 2:
                titulares.append(encontrados[1].strip())
            elif encontrados:
                titulares.append(encontrados[0].strip())
            else:
                titulares.append(None)

    return titulares

# ---------- FORMATO 2 ----------

def extraer_titulares_formato2(ruta_pdf):
    titulares = []

    patron = r"Número de contrato:\s*(\d+)"

    with pdfplumber.open(ruta_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text()
            if not texto:
                titulares.append(None)
                continue

            match = re.search(patron, texto)
            titulares.append(match.group(1) if match else None)

    return titulares


# ---------- SELECTOR GENERAL ----------
def extraer_titulares_pdf(ruta_pdf, formato):
    if formato == 0:
        return extraer_titulares_formato0(ruta_pdf)
    elif formato == 1:
        return extraer_titulares_formato1(ruta_pdf)
    elif formato == 2:
        return extraer_titulares_formato2(ruta_pdf)
    else:
        raise ValueError(f"Formato de titulares no soportado: {formato}")