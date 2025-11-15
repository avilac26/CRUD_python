#Función para agregar nombres
def guardar(nombre_archivo,nuevo_nombre):                       #Recibe el nombre del archivo y un nombre y lo agrega al texto
    with open(nombre_archivo, "a") as archivo:                  #Se abre el texto para agregar
        archivo.write(nuevo_nombre+"\n")                        #Se agrega el nombre al texto
    print("Nombre", nuevo_nombre, "agregado exitosamente.")

#Función para leer nombres     
def leer(nombre_archivo):                                       #Recibe el nombre del archivo
    lista=[]                                                    #Se crea una lista vacía para agregar los nombres del archivo
    with open(nombre_archivo, "r") as archivo:                  #Se abre el texto para leer
        for linea in archivo:
            lista.append(linea.strip())                         #Cada nombre en el archivo se agrega a la lista
    print("La lista de nombres es la siguiente:")
    for nombre in lista:
        print(nombre)                                           #Se imprime los nombres de la lista

#Función para actualizar nombres 
def actualizar(nombre_archivo,actualizar_nombre):                                     #Recibe el nombre del archivo y un nombre y lo actualiza en el texto
    with open(nombre_archivo, "r") as archivo:                                        #Se abre el texto para leer
        lista=[]                                                                      #Se crea una lista vacía para agregar los nombres del archivo
        for linea in archivo:
            lista.append(linea.strip())                                               #Cada nombre en el archivo se agrega a la lista
        #Condicional si el nombre está en la lista
        if actualizar_nombre in lista:
            posicion=lista.index(actualizar_nombre)                                   #Se identifica la posición del nombre a actualizar en la lista
            nombre_actualizado=input("Digite el nombre actualizado: ")                #Se consulta el nombre deseado
            lista[posicion]=nombre_actualizado                                        #Se cambia el nombre en la lista
            print("Nombre", actualizar_nombre, "actualizado exitosamente.")
        else:
            print("El nombre", actualizar_nombre, "no se encuentra en la lista.")     #Se notifica si el nombre no se encuentra en el texto
    with open(nombre_archivo, "w") as archivo:                                        #Se abre el texto para modificar
        for nombre in lista:
            archivo.write(nombre+"\n")                                                #Se modifica el texto con la lista nueva

#Función para eliminar nombres 
def eliminar(nombre_archivo,eliminar_nombre):                                         #Recibe el nombre del archivo y un nombre a eliminar
    with open(nombre_archivo, "r") as archivo:                                        #Se abre el texto para leer
        lista=[]                                                                      #Se crea una lista vacía para agregar los nombres del archivo
        for linea in archivo:
            lista.append(linea.strip())                                               #Cada nombre en el archivo se agrega a la lista
        #Condicional si el nombre está en la lista
        if eliminar_nombre in lista:
            lista.remove(eliminar_nombre)                                             #Se elimina el nombre de la lista
            print("Nombre", eliminar_nombre, "eliminado exitosamente.")
        else:
            print("El nombre", eliminar_nombre, "no se encuentra en la lista.")       #Se notifica si el nombre no se encuentra en el texto
    with open(nombre_archivo, "w") as archivo:                                        #Se abre el texto para modificar
        for nombre in lista: 
            archivo.write(nombre+"\n")                                                #Se modifica el texto con la lista nueva

#Función para empezar el programa
def menu_principal():
    seguir = True
    while seguir:                                                                     #Se establece booleano para que el programa se mantenga activo
        #Se da a conocer las opciones
        print("===¿Que desea hacer?===")
        print("1. Agregar nombre")
        print("2. Consultar nombres")
        print("3. Eliminar nombre")
        print("4. Actualizar nombre")
        print("5. Salir")
        decision=input("")                                                            #Se consulta la decisión al usuario
        #Condicionales según la decisión del usuario
        if decision == "1":
            nuevo_nombre=input("Digite el nombre que desea agregar: ")                #Se consulta el nombre a agregar al usuario
            guardar("texto.txt",nuevo_nombre)                                         #Se lleva a cabo la función para agregar nombres
        elif decision == "2":
            leer("texto.txt")                                                         #Se lleva a cabo la función para leer nombres
        elif decision == "3":
            eliminar_nombre=input("Digite el nombre que desea eliminar: ")            #Se consulta el nombre a eliminar al usuario
            eliminar("texto.txt",eliminar_nombre)                                     #Se lleva a cabo la función para eliminar nombres
        elif decision == "4":
            actualizar_nombre=input("Digite el nombre que desea actualizar: ")        #Se consulta el nombre a actualizar al usuario
            actualizar("texto.txt",actualizar_nombre)                                 #Se lleva a cabo la función para actualizar nombres
        elif decision == "5":
            seguir = False                                                            #Se cambia el booleano para que el programa termine
            print("Gracias por su interacción.")
        else:
            print("Seleccione una opción válida.")

#Función para empezar el programa      
menu_principal()