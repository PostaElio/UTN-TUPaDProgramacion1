intentos = 0
clave_actual = "python123"
while intentos < 3:
    usuario = input(f"Intento {intentos + 1}/3 - Usuario: ")
    clave = input(f"Clave: ")
    if usuario == "alumno" and clave == clave_actual:
        print("Acceso concedido.")
        while True:
            print("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
            opcion = input("Opción: ")
            while not (opcion.isdigit()):
                print("Error: ingrese un número válido.")
                opcion = input("Opción: ")
            while not (1 <= int(opcion) <= 4):
                print("Error: opción fuera de rango.")
                opcion = input("Opción: ")
            opcion = int(opcion)
            if opcion == 1:
                print("Inscripto")
            elif opcion == 2:
                nueva_clave = input("Nueva clave: ")
                while not (len(nueva_clave) >= 6):
                    print("Error: mínimo 6 caracteres.")
                    nueva_clave = input("Nueva clave: ")
                confirmacion = input("Confirme la nueva clave: ")
                if nueva_clave == confirmacion:
                    clave_actual = nueva_clave
                    print("Clave cambiada exitosamente.")
                else:
                    print("Las claves no coinciden. Intente de nuevo.")
            elif opcion == 3:
                print("¡Sigue adelante, puedes lograrlo!")
            elif opcion == 4:
                print("Saliendo del programa.")
                break
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1
        if intentos == 3:
            print("Cuenta bloqueada")