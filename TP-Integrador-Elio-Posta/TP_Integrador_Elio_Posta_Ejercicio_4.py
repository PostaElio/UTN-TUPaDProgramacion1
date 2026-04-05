energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
cantidad_de_intentos = 0

nombre_agente = input("Ingrese su nombre de agente: ")
while not nombre_agente.isalpha():
    nombre_agente = input("Error. Ingrese un nombre válido (solo letras): ")

while cerraduras_abiertas <= 3:
    if energia <= 0 or tiempo <= 0:
        print("DERROTA")
        print("Se han agotado los recursos. La misión ha fallado.")
        break
    if cerraduras_abiertas == 3:
        print("VICTORIA")
        print(f"¡Felicidades, agente {nombre_agente}! Has abierto las 3 cerraduras y completado la misión.")
        break
    if alarma and tiempo <= 3:
        print("DERROTA")
        print("Se bloqueo es sistema y la alarma se ha activado.")
        break
    
    print("\nMenú:")
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")
    
    opcion = input("Opción: ")
    while not (opcion.isdigit()):
        print("Error: ingrese un número válido.")
        opcion = input("Seleccione una opción (1-3): ")
    while not (1 <= int(opcion) <= 3):
        print("Error: opción fuera de rango.")
        opcion = input("Seleccione una opción (1-3): ")

    opcion = int(opcion)
    if opcion == 1:
        cantidad_de_intentos += 1
        if energia >= 20 and tiempo >= 2:
                energia -= 20
                tiempo -= 2
        if energia < 40:
            numero = input("Introduza un número del 1 al 3: ")
            while not (numero.isdigit() and 1 <= int(numero) <= 3):
                print("Error: ingrese un número válido (1-3).")
                numero = input("Introduza un número del 1 al 3: ")
            if numero == "3":
                alarma = True
                print("La alarma se ha activado.")
        if not alarma:
            cerraduras_abiertas += 1
            print(f"Cerradura forzada exitosamente. Cerraduras abiertas: {cerraduras_abiertas}")
        if cantidad_de_intentos >= 3:
            print("La alarma se ha activado.")
            alarma = True
            continue
        print(f"Estado de recursos - Energía: {energia}, Tiempo restante: {tiempo}, Cerraduras abiertas: {cerraduras_abiertas}/3")
    elif opcion == 2:
        if cantidad_de_intentos == 2:
            cantidad_de_intentos = 0
        if energia >= 10 and tiempo >= 3:
            energia -= 10
            tiempo -= 3
            for i in range(4):
                print(f"Intentando abrir la cerradura {i + 1}...")
                codigo_parcial += "A"
                
            if(len(codigo_parcial) >= 8):
                cerraduras_abiertas += 1
                print(f"Cerradura forzada exitosamente. Cerraduras abiertas: {cerraduras_abiertas}")
        else:
            print("No hay suficiente energía o tiempo para obtener el código parcial.")
        print(f"Estado de recursos - Energía: {energia}, Tiempo restante: {tiempo}, Cerraduras abiertas: {cerraduras_abiertas}/3")
    elif opcion == 3:
        if cantidad_de_intentos == 2:
            cantidad_de_intentos = 0
    
        tiempo -= 1
        energia = min(100, energia + 15)
        if alarma:
            energia = max(0, energia - 10)
        print(f"Estado de recursos - Energía: {energia}, Tiempo restante: {tiempo}, Cerraduras abiertas: {cerraduras_abiertas}/3")

