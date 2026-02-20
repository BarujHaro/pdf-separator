import pdfplumber
import re

def extraer_conceptos_pdf(ruta_pdf):
    conceptos=[]

    def extraer_concepto(texto):
        patron = r"Concepto:\s*([^\n]+)"
        resultado = re.search(patron, texto, re.IGNORECASE)

        if resultado:
            return resultado.group(1).strip()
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
   