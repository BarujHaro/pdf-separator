from PyPDF2 import PdfReader, PdfWriter
import re
import os
import sys

if getattr(sys, 'frozen', False):
    ruta_base = os.path.dirname(sys.executable)
else:
    ruta_base = os.path.dirname(os.path.abspath(__file__))

salida = os.path.join(ruta_base, "salidas")
os.makedirs(salida, exist_ok=True)


def divisor_de_pdf(ruta, titularesArray, conceptosArray, numero, formato):
    reader = PdfReader(ruta)
    for i in range(len(reader.pages)):
        writer = PdfWriter()
        writer.add_page(reader.pages[i])

        titular = titularesArray[i] or "SIN_TITULAR"
        concepto = conceptosArray[i] or "SIN_CONCEPTO"

        if (formato == 2):
            nombre_limpio = re.sub(r'[\\/*?:"<>|]', '', f"BBVA {titular} {concepto}")
        else:
            nombre_limpio = re.sub(r'[\\/*?:"<>|]', '', f"{numero} {titular} {concepto}")

        ruta_salida = os.path.join(salida, f"{nombre_limpio}.pdf")

        with open(ruta_salida, "wb") as f:
            writer.write(f)

        numero += 1