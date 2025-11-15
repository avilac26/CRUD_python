def leer(nombre_archivo):
    lista=[]
    with open(nombre_archivo, "r") as archivo:
        for linea in archivo:
            lista.append(linea.strip())
    print("La lista de nombres es la siguiente:")
    for nombre in lista:
        print(nombre)