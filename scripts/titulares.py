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

    patron_regex = (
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
                
            # ---------- INTENTO 1: REGEX ----------
            encontrados = re.findall(patron_regex, texto)
            nombre = None

            if len(encontrados) >= 2:
                candidato = encontrados[1].strip()
            elif encontrados:
                candidato = encontrados[0].strip()
            else:
                candidato = None

            if candidato and len(candidato.split()) >= 3:
                nombre = " ".join(candidato.split())

            # ---------- INTENTO 2: FORMATO ROTO ----------
            if not nombre:
                lineas = [l.strip() for l in texto.splitlines() if l.strip()]

                for i, linea in enumerate(lineas):
                    if (
                        "Titular de la cuenta:" in linea
                        and linea.count("Titular de la cuenta:") == 2
                        and i - 1 >= 0
                        and i + 1 < len(lineas)
                    ):
                        anterior = lineas[i - 1]
                        siguiente = lineas[i + 1]

                        if (
                            re.fullmatch(r"[A-ZÁÉÍÓÚÑ\s]+", anterior)
                            and re.fullmatch(r"[A-ZÁÉÍÓÚÑ]{3,}", siguiente)
                        ):
                            nombre = f"{anterior} {siguiente}"
                            break

            titulares.append(nombre)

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


def limpiar_dato_no_verificado(texto):
    if "Dato no verificado por esta institución" in texto:
        texto = texto.replace(
            "Dato no verificado por esta institución",
            ""
        )

    return " ".join(texto.split())

# ---------- FORMATO 3 ----------
def extraer_titulares_formato3(ruta_pdf):
    titulares = []

    # IMPORTANTE:
    # Aquí usamos [ \t] y NO \s para evitar que el regex
    # cruce saltos de línea.
    patron_regex = (
    r"Titular de la cuenta:[ \t]*"
    r"((?!Dato\b)[A-ZÁÉÍÓÚÑ]+(?:[ \t]+(?!Dato\b)[A-ZÁÉÍÓÚÑ]+)*)"
    r"(?=[ \t]+Titular de la cuenta:|"
    r"[ \t]+Fecha de creación:|"
    r"[ \t]+Divisa de la cuenta:|"
    r"[ \t]+CV Dato no verificado|"
    r"[ \t]+Dato no verificado|"
    r"[ \t]+Banco beneficiario:|"
    r"[ \t]*$)"
)

    with pdfplumber.open(ruta_pdf) as pdf:

        for pagina in pdf.pages:

            texto = pagina.extract_text()
            nombre = None

            if not texto:
                titulares.append(None)
                continue

            # ==================================================
            # INTENTO 1: REGEX
            # ==================================================

            encontrados = re.findall(patron_regex, texto)

            if len(encontrados) >= 2:
                candidato = encontrados[1].strip()

            elif encontrados:
                candidato = encontrados[0].strip()

            else:
                candidato = None

            if candidato and len(candidato.split()) >= 2:
                nombre = " ".join(candidato.split())

            # ==================================================
            # INTENTO 2: FORMATO ROTO
            # ==================================================

            if not nombre:

                lineas = [
                    l.strip()
                    for l in texto.splitlines()
                    if l.strip()
                ]

                for i, linea in enumerate(lineas):

                    if "Titular de la cuenta:" not in linea:
                        continue

                    posiciones = [
                        m.start()
                        for m in re.finditer(
                            r"Titular de la cuenta:",
                            linea
                        )
                    ]

                    if len(posiciones) >= 2:

                        # ======================================
                        # SEGUNDO TITULAR
                        # ======================================

                        inicio = (
                            posiciones[1]
                            + len("Titular de la cuenta:")
                        )

                        candidato = linea[inicio:].strip()

                        # ======================================
                        # REVISAR SIGUIENTE LÍNEA
                        # ======================================

                        if i + 1 < len(lineas):

                            siguiente = lineas[i + 1].strip()

                            # ----------------------------------
                            # CASO:
                            #
                            # PAPEL SA DE CV
                            # CV
                            #
                            # El CV de la siguiente línea
                            # es un duplicado -> NO agregarlo.
                            # ----------------------------------

                            if siguiente == "CV":

                                if not candidato.endswith(" CV"):
                                    # Si por alguna razón no estaba
                                    # en la línea anterior, no lo
                                    # agregamos de todos modos.
                                    pass

                            # ----------------------------------
                            # CASO:
                            #
                            # ROQUE COVARRUBIAS
                            # CV GONZALEZ
                            #
                            # Quitamos CV y conservamos GONZALEZ
                            # ----------------------------------

                            elif siguiente.startswith("CV "):

                                siguiente = re.sub(
                                    r"^CV[ \t]+",
                                    "",
                                    siguiente
                                ).strip()

                                if siguiente:
                                    candidato = (
                                        candidato
                                        + " "
                                        + siguiente
                                    )

                            # ----------------------------------
                            # Otra continuación normal
                            # ----------------------------------

                            elif siguiente:
                                candidato = (
                                    candidato
                                    + " "
                                    + siguiente
                                )

                        candidato = " ".join(candidato.split())
                        candidato = limpiar_dato_no_verificado(candidato)

                        if candidato:
                            nombre = candidato
                            break

            # ==================================================
            # LIMPIEZA FINAL
            # ==================================================

            if nombre:
                nombre = " ".join(nombre.split())

            titulares.append(nombre)

    return titulares

# ---------- SELECTOR GENERAL ----------
def extraer_titulares_pdf(ruta_pdf, formato):
    if formato == 0:
        return extraer_titulares_formato0(ruta_pdf)
    elif formato == 1:
        return extraer_titulares_formato1(ruta_pdf)
    elif formato == 2:
        return extraer_titulares_formato2(ruta_pdf)
    elif formato == 3:
        return extraer_titulares_formato3(ruta_pdf)
    else:
        raise ValueError(f"Formato de titulares no soportado: {formato}")

#ruta= "-"
#print(extraer_titulares_pdf(ruta,3))