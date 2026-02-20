import pdfplumber
import re

def extraer_titulares_pdf(ruta_pdf):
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