# Trabajo con Archivos de Texto en Python

# ---------------------------
# Escritura en el archivo
# ---------------------------

# Abrimos (o creamos) el archivo "my_notes.txt" en modo escritura ("w").
# Esto sobrescribirá el archivo si ya existe.
archivo = open("my_notes.txt", "w")

# Escribimos tres líneas de notas personales usando write()
archivo.write("Nota 1: Hoy aprendí a manejar archivos en Python.\n")
archivo.write("Nota 2: Es importante cerrar los archivos después de usarlos.\n")
archivo.write("Nota 3: Python hace que trabajar con archivos sea sencillo.\n")

# Cerramos el archivo para guardar los cambios
archivo.close()


# ---------------------------
# Lectura del archivo
# ---------------------------

# Abrimos el archivo en modo lectura ("r")
archivo = open("my_notes.txt", "r")

# Leemos el contenido línea por línea usando readline()
print("Contenido del archivo:\n")
linea = archivo.readline()  # Lee la primera línea
while linea:                # Mientras no sea una línea vacía
    print(linea.strip())    # .strip() elimina los saltos de línea al imprimir
    linea = archivo.readline()

# Cerramos el archivo después de la lectura
archivo.close()