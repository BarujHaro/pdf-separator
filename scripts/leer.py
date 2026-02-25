import pdfplumber

ruta_pdf = "C:/Users/baruj/OneDrive/Desktop/dividirPDFS/Comprobante Pago Interbancario.pdf"
#ruta_pdf = "C:/Users/baruj/OneDrive/Desktop/dividirPDFS/scripts/salidas/4 GABRIELA CEBALLOS MACIAS CONSULTA.pdf"


def contar_columnas(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        table = pdf.pages[0].extract_table()
        if table:
            return len(table[0])
    return 0
print("columnas")
print(contar_columnas(ruta_pdf))

with pdfplumber.open(ruta_pdf) as pdf:
    for i, pagina in enumerate(pdf.pages):
        texto = pagina.extract_text()
        print(f"--- Página {i + 1} ---")
        print(texto)