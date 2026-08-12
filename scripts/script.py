
from .conceptos import extraer_conceptos_pdf 
from .titulares import extraer_titulares_pdf

#General
from .dividir_PDF import divisor_de_pdf
from .formatosDetector import detectar_tipo_documento

def procesador_PDF(ruta, num):

    formato = detectar_tipo_documento(ruta)

    conceptosArray = extraer_conceptos_pdf(ruta, formato)
    titularesArray = extraer_titulares_pdf(ruta, formato)       
    

    divisor_de_pdf(ruta, titularesArray, conceptosArray, num, formato)
