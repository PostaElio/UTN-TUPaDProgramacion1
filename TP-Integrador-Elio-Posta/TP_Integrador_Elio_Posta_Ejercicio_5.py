print("--- BIENVENIDO A LA ARENA ---")
nombre_gladiador = input("Nombre del Gladiador: ")
while not nombre_gladiador.isalpha():
    print("Error: Solo se permiten letras.")
    nombre_gladiador = input("Nombre del Gladiador: ")

gladiador_vida = 100
enemigo_vida = 100
pociones_vida = 3
gladiador_danio_base = 15
enemigo_danio_base = 12
turno_gladiador = True
flag_mensaje_turno = False

print("=== INICIO DEL COMBATE ===")

while gladiador_vida > 0 and enemigo_vida > 0:
    if(flag_mensaje_turno):
        print("=== NUEVO TURNO ===")
    else: 
        flag_mensaje_turno = True

    print(f"{nombre_gladiador} (HP: {gladiador_vida}) vs Enemigo (HP: {enemigo_vida}) | Pociones: {pociones_vida}")
       
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    opcion = input("Opción: ")
    while not (opcion.isdigit()):
        print("Error: ingrese un número válido.")
        opcion = input("Opción: ")
    while not (1 <= int(opcion) <= 3):
        print("Error: opción fuera de rango.")
        opcion = input("Opción: ")
    opcion = int(opcion)
    if opcion == 1:
        if(enemigo_vida < 20):
            print("¡Golpe Critico!")
            danio = gladiador_danio_base * 1.5
        else:
            danio = gladiador_danio_base
        enemigo_vida = max(0, enemigo_vida - danio)
        print(f"¡Atacaste al enemigo por {danio} puntos de daño!")
    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            enemigo_vida = max(0, enemigo_vida - 5)
            print("> Golpe conectado por 5 de daño")

    elif opcion == 3:
        if pociones_vida > 0:
            pociones_vida -= 1
            gladiador_vida = min(100, gladiador_vida + 30)
        else:
            print("¡No quedan pociones!")
    if enemigo_vida > 0:
        gladiador_vida = max(0, gladiador_vida - enemigo_danio_base)
        print(f"¡El enemigo te atacó por {enemigo_danio_base} puntos de daño!")
                

if gladiador_vida > 0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")