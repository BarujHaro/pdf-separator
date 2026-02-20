from .conceptos import extraer_conceptos_pdf 
from .titulares import extraer_titulares_pdf
from .dividir_PDF import divisor_de_pdf

def procesar_PDFs(ruta, num):
    conceptosArray = extraer_conceptos_pdf(ruta)
    titularesArray = extraer_titulares_pdf(ruta)

    divisor_de_pdf(ruta, titularesArray, conceptosArray, num)
