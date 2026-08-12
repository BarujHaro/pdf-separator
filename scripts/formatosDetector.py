import pdfplumber

def detectar_tipo_documento(pdf_path):
    
    with pdfplumber.open(pdf_path) as pdf:
        texto_completo = ""
        
        for pagina in pdf.pages:
            # Intentar extraer tabla primero
            tabla = pagina.extract_table()
            
            if tabla:
                # Procesar tabla incluyendo TODOS los textos, incluso los que no están en celdas
                for fila in tabla:
                    for celda in fila:
                        if celda:  # Si la celda tiene contenido
                            texto_completo += str(celda) + " "
                
                # También extraer texto normal de la página por si hay texto fuera de la tabla
                texto_extra = pagina.extract_text()
                if texto_extra:
                    texto_completo += " " + texto_extra
            else:
                # Si no hay tabla, extraer texto normal
                texto = pagina.extract_text()
                if texto:
                    texto_completo += texto + "\n"

        texto_completo = texto_completo.lower()
        # Clasificar el documento basado en el texto extraído

        if "pago mismo banco" in texto_completo or "grupo pago mismo banco" in texto_completo or "traspaso mismo banco" in texto_completo or "grupo pago interbancario" in texto_completo:
            
            return 3

        if "pago interbancario" in texto_completo or "pagos interbancarios" in texto_completo:
            
            return 1  # Comprobante de Pago
        
        elif "recalendarización" in texto_completo or "crédito líquido" in texto_completo:
            
            return 2  # Recalendarización de Crédito
        else:
            return 0  # Formato sin tablas / Desconocido
