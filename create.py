def guardar(nombre_archivo,nuevo_nombre):
    with open(nombre_archivo, "a") as archivo:
        archivo.write(nuevo_nombre+"\n")
    print("Nombre", nuevo_nombre, "agregado exitosamente.")