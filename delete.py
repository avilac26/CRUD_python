def eliminar(nombre_archivo,eliminar_nombre):
    with open(nombre_archivo, "r") as archivo:
        lista=[]
        for linea in archivo:
            lista.append(linea.strip())
        if eliminar_nombre in lista:
            lista.remove(eliminar_nombre)
            print("Nombre", eliminar_nombre, "eliminado exitosamente.")
        else:
            print("El nombre", eliminar_nombre, "no se encuentra en la lista.")
    with open(nombre_archivo, "w") as archivo:
        for nombre in lista:
            archivo.write(nombre+"\n")