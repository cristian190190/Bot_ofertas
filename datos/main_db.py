import  conexion_db 
data = conexion_db.Conect()


while True:

    print("\n\n--- Menu de prueba --- \n\n",
        "Seleccione una opcion \n",
        "1. lista seguimiento completa \n",
        "2. listar Juego mas reciente\n",
        "3. Agregar juego \n",
        "4. Quitar juego \n",
        "5. Salir \n")
    opcion = int(input('opcion: '))

    if opcion == 1:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        lista = data.obtener_lista_completa(id_servidor)
        for i in lista:
            print(i)

    if opcion == 2:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        lista = data.obtener_lista_reciente(id_servidor)
        for i in lista:
            print(i)

    if opcion == 3:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        nombre = input("Nombre juego: ")
        precio = float(input("Precio: $"))
        fecha = '2024-08-20'
        juego = [nombre, precio, fecha]
        print(juego[0])
        print(juego)
        data.add_juego_lista(id_servidor, juego)

    if opcion ==4:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        nombre = input("Nombre juego: ")
        precio = 8000
        fecha = '2024-08-20'
        juego = [nombre, precio, fecha]
        data.delete_juego_lista(id_servidor,juego)
    
    if opcion == 5:
        data.cerrar_conexion()
        break
        
