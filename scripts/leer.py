import pdfplumber

ruta_pdf = "ruta"
 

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