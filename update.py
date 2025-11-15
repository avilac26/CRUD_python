def actualizar(nombre_archivo,actualizar_nombre):
    with open(nombre_archivo, "r") as archivo:
        lista=[]
        for linea in archivo:
            lista.append(linea.strip())
        if actualizar_nombre in lista:
            posicion=lista.index(actualizar_nombre)
            nombre_actualizado=input("Digite el nombre actualizado: ")
            lista[posicion]=nombre_actualizado
            print("Nombre", actualizar_nombre, "actualizado exitosamente.")
        else:
            print("El nombre", actualizar_nombre, "no se encuentra en la lista.")
    with open(nombre_archivo, "w") as archivo:
        for nombre in lista:
            archivo.write(nombre+"\n")