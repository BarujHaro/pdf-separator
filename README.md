pdf-separator

Herramienta para dividir PDF por página, nombrando por titular y concepto de polizas.


1. Ejecutar el archivo
2. Seleccionar el archivo
3. Selecionar número de poliza
4. Hacer clic en Procesar

Para convertir a ejecutable

python -m PyInstaller --onefile --windowed --name "Separador de PDF" --hidden-import=pdfplumber --hidden-import=pdfminer --clean main.py