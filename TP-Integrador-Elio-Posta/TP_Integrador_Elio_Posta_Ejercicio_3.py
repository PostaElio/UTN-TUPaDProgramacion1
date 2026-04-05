operador = input("Ingrese el nombre del operador: ")
while not operador.isalpha():
    operador = input("Error. Ingrese un nombre válido (solo letras): ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

while True:
    print("\nMenú:")
    print("1. Reservar turno")
    print("2. Cancelar turno (por nombre)")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    opcion = input("Opción: ")
    while not (opcion.isdigit()):
        print("Error: ingrese un número válido.")
        opcion = input("Seleccione una opción (1-5): ")
    while not (1 <= int(opcion) <= 5):
        print("Error: opción fuera de rango.")
        opcion = input("Seleccione una opción (1-5): ")
    opcion = int(opcion)

    if opcion == 1:
        dia = input("Elegir dia(1=Lunes, 2=Martes): ")
        while not (dia.isdigit() and 1 <= int(dia) <= 2):
            print("Error: ingrese un número válido (1 o 2).")
            dia = input("Elegir dia(1=Lunes, 2=Martes): ")
        nombre = input("Nombre del cliente: ")
        while not nombre.isalpha():
            print("Error: ingrese un nombre válido (solo letras).")
            nombre = input("Nombre del cliente: ")
        if dia == "1" and nombre != lunes1 and nombre != lunes2 and nombre != lunes3 and nombre != lunes4:
            if lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            else:
                lunes4 = nombre
            print("Se reservó el turno correctamente.")
        elif dia == "2" and nombre != martes1 and nombre != martes2 and nombre != martes3:
            if martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            else:
                martes3 = nombre
            print("Se reservó el turno correctamente.")
        else:
            print("Error: el cliente ya tiene un turno reservado para ese día.")
            
    elif opcion == 2:
        dia = input("Elegir dia(1=Lunes, 2=Martes): ")
        while not (dia.isdigit() and 1 <= int(dia) <= 2):
            print("Error: ingrese un número válido (1 o 2).")
            dia = input("Elegir dia(1=Lunes, 2=Martes): ")
        nombre = input("Nombre del cliente: ")
        while not nombre.isalpha():
            print("Error: ingrese un nombre válido (solo letras).")
            nombre = input("Nombre del cliente: ")
        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
            elif lunes2 == nombre:
                lunes2 = ""
            elif lunes3 == nombre:
                lunes3 = ""
            elif lunes4 == nombre:
                lunes4 = ""
            else:
                print("No se encontró el turno para ese cliente en Lunes.")
        elif dia == "2":
            if martes1 == nombre:
                martes1 = ""
            elif martes2 == nombre:
                martes2 = ""
            elif martes3 == nombre:
                martes3 = ""
            else:
                print("No se encontró el turno para ese cliente en Martes.")

    elif opcion == 3:
        dia = input("Elegir dia(1=Lunes, 2=Martes): ")
        while not (dia.isdigit() and 1 <= int(dia) <= 2):
            print("Error: ingrese un número válido (1 o 2).")
            dia = input("Elegir dia(1=Lunes, 2=Martes): ")
        print("Turnos del día {}:".format("Lunes" if dia == "1" else "Martes"))
        if dia == "1":
            print(f"1. {lunes1 if lunes1 != '' else 'libre'}")
            print(f"2. {lunes2 if lunes2 != '' else 'libre'}")
            print(f"3. {lunes3 if lunes3 != '' else 'libre'}")
            print(f"4. {lunes4 if lunes4 != '' else 'libre'}")
        else:
            print(f"1. {martes1 if martes1 != '' else 'libre'}")
            print(f"2. {martes2 if martes2 != '' else 'libre'}")
            print(f"3. {martes3 if martes3 != '' else 'libre'}")

    elif opcion == 4:
        print("Turnos ocupados y disponibles por día")
        turnos_disponibles_lunes = 0
        if lunes1 == "": turnos_disponibles_lunes += 1
        if lunes2 == "": turnos_disponibles_lunes += 1
        if lunes3 == "": turnos_disponibles_lunes += 1
        if lunes4 == "": turnos_disponibles_lunes += 1

        turnos_disponibles_martes = 0
        if martes1 == "": turnos_disponibles_martes += 1
        if martes2 == "": turnos_disponibles_martes += 1
        if martes3 == "": turnos_disponibles_martes += 1
        print(f"Dia con mas turnos disponibles: {'Lunes' if turnos_disponibles_lunes > turnos_disponibles_martes else 'Martes' if turnos_disponibles_martes > turnos_disponibles_lunes else 'Ambos días tienen la misma cantidad de turnos disponibles'}")
        print("Lunes:")
        print(f"1. {lunes1 if lunes1 != '' else 'libre'}")
        print(f"2. {lunes2 if lunes2 != '' else 'libre'}")
        print(f"3. {lunes3 if lunes3 != '' else 'libre'}")
        print(f"4. {lunes4 if lunes4 != '' else 'libre'}")
        print("Martes:")
        print(f"1. {martes1 if martes1 != '' else 'libre'}")
        print(f"2. {martes2 if martes2 != '' else 'libre'}")
        print(f"3. {martes3 if martes3 != '' else 'libre'}")
        

    elif opcion == 5:
        print(f"Cerrando sistema. ¡Hasta luego, {operador}!")
        break