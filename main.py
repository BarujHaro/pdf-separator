from scripts.script import procesador_PDF

import customtkinter as ctk
from tkinter import filedialog

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Divisor de PDFs")
app.geometry("500x300")

ruta_seleccionada = ""
numero_ingresado = 0

def seleccionar_pdf():
    global ruta_seleccionada
    ruta_seleccionada = filedialog.askopenfilename(
        filetypes=[("PDF files", "*.pdf")]
    )

    if ruta_seleccionada:
        
        nombre_archivo = ruta_seleccionada.split("/")[-1]
        label_ruta.configure(text=f"Archivo elegido: {nombre_archivo}")
        label_resultado.configure(text="")
    else:
        label_ruta.configure(text="No se seleccionó ningún archivo")

def obtener_numero():
    global numero_ingresado
    valor = entry.get().strip()
    if valor == "":
        numero_ingresado=0
        return True
    try:
        numero_ingresado=int(valor)
        if numero_ingresado < 0:
            raise ValueError("El número no puede ser negativo")
        return True

    except ValueError as e: 
        label_resultado.configure(text=f"Error: {str(e)}", text_color="red")
        return False

def procesar_PDF():
    if not ruta_seleccionada:
        label_resultado.configure(text="Error: Selecciona un PDF", text_color="red")

    if not obtener_numero(): 
        return
    
    try:
        label_resultado.configure(text="Procesando...", text_color="yellow")
        app.update()
        obtener_numero()   
        procesador_PDF(ruta_seleccionada, numero_ingresado )
        label_resultado.configure(text="Proceso finalizado", text_color="green")
    except Exception as e:
        label_resultado.configure(text=f"Error inesperado: {str(e)}", text_color="red")



btn = ctk.CTkButton(app, text="Seleccionar PDF", command=seleccionar_pdf)
btn.pack(pady=20)

label_ruta = ctk.CTkLabel(app, text="No se seleccionó ningún archivo")
label_ruta.pack(pady=5)

entry = ctk.CTkEntry(app, placeholder_text="000")
entry.pack(pady=20, padx=10)

btn2 = ctk.CTkButton(app, text="Procesar", command=procesar_PDF)
btn2.pack(pady=10)

label_resultado = ctk.CTkLabel(app, text="")
label_resultado.pack(pady=10)

app.mainloop()
