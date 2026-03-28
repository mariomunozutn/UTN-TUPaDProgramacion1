energia = 100
tiempo = 12
MENU = "\n [ MENÚ PRINCIPAL ] \n | 1. Forzar cerradura | 2. Hackear panel | 3. Descansar \n"
CODIGO = "ABCLKDFJ"
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

nombre_agente = ""
nombre_agente_valido = False

# 1_ ingresar nombre del agente
nombre_operador = ""
while not nombre_agente_valido:
    nombre_operador = input("Por favor, ingrese su nombre de agente: ")
    
    if nombre_operador.isalpha():
        nombre_agente_valido = True
    else:
        print("[ERROR] - Nombre de agente no valido, solo se admiten letras")
        continue
    
# 2_ mostrar opcions de menu

opcion_elegida = ""
forzar_cerradura_intentos = 0
bloqueado = False
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:
    # si alarma == True y tiempo <= 3 y todavía no se abrie la bóveda, el sistema
    # se bloquea y se pierde
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("[ SISTEMA BLOQUEADO ]")
        print("[ FIN DEL JUEGO ]")
        bloqueado = True
        break
        
    print(MENU)
    opcion_elegida = input("Ingrese el número de una de las opciones presente en el menu principal: ")
    if not(opcion_elegida.isdigit() and int(opcion_elegida) > 0 and int(opcion_elegida) <= 3):
        print("\n [ ERROR ] - Opción de menú no valida. Intentelo nuevamente\n")
        continue
        
    if opcion_elegida == "1":
        # inciar contador de intentos
        forzar_cerradura_intentos += 1
        
        # por cada intento restar -20 de energia y -2 de tiempo
        energia -= 20
        tiempo -= 2
        
        # refla anti-spam. Si es la tercera vez conseguitiva se ativa alarma y no abre
        if forzar_cerradura_intentos >= 3:
            alarma = True
            print("[ RING...RING...]")
            forzar_cerradura_intentos = 0
            continue
        
        if energia <= 0 or tiempo <= 0:
            break
        
        # si esta por debajo de 40 hay riesgo de alarma
        if energia < 40:
            entero_valido = False
            while not entero_valido:
                entero = input("Escriba un número entero entre 1 y 3: ")
                if entero.isdigit() and int(entero) >= 1 and int(entero) <= 3:
                    entero_valido = True
                else:
                    continue
                
                # si eligió 3 se activa alrma 
                if entero == "3":
                    alarma = True
                    print("[ RING...RING...]")
            
            # si no hay alarma se abre la cerradura  
            if not alarma:
                cerraduras_abiertas += 1 
                print(f"[ SE ABRIÓ UNA NUEVA CERRADURA ] - [ CERRADURAS ABIERTAS {cerraduras_abiertas}/3]")
                if cerraduras_abiertas == 3:
                    print("[ VICTORIA! ]")
                    print("[ FIN DEL JUEGO ]")
                    break
        else:
            # si no hay alarma se abre la cerradura
            if not alarma:
                cerraduras_abiertas += 1
                print(f"[ SE ABRIÓ UNA NUEVA CERRADURA ] - [ CERRADURAS ABIERTAS {cerraduras_abiertas}/3]")
                if cerraduras_abiertas == 3:
                    print("[ VICTORIA! ]")
                    print("[ FIN DEL JUEGO ]")
                    break
                
    elif opcion_elegida == "2":
        # reiniciar contador cerradura
        forzar_cerradura_intentos = 0
        
        # descontar tiempo y energia
        energia -= 10
        tiempo -= 3
        
        
        print("Descifrando codigo...")
        inicio = len(codigo_parcial)
        # la primera vez se ejecuta desde el 0 hasta el 3. Se ejecuta 4 veces
        # las proximas veces utiliza empieza desde la cantidad de letras guardadas + 4
        for x in range(inicio, inicio + 4):
            if x < len(CODIGO):
                codigo_parcial = codigo_parcial + CODIGO[x]
            print(codigo_parcial)
        
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas += 1
            print(f"[ SE ABRIÓ UNA NUEVA CERRADURA ] - [ CERRADURAS ABIERTAS {cerraduras_abiertas}/3]")
            if cerraduras_abiertas == 3:
                print("[ VICTORIA! ]")
                print("[ FIN DEL JUEGO ]")
                break
                
    elif opcion_elegida == "3":
        # reiniciar contador de la cerradura
        forzar_cerradura_intentos = 0
        # restar -1 de tiempo 
        tiempo -= 1
        
        # verificar si la alrma está activa, si esta activa se restan -10 energía
        
        if alarma:
            energia -= 10
            print("[ RING...RING...]")
            print(f"ENERGIA -10 - {energia}/100")
            continue
        
        #si energia es menor a 100 sumar15 por descansar
        if energia < 100:
            # estoy sumado de a 1 para no superar el limite de 100. 
            # uso este método porque no sé si puedo utilizar la funcion min. Infiero esto porque nu puedo 
            # usar lista ni try exc
            for incremento in range(1, 16):
                if energia == 100:
                    break
                else: 
                    energia += 1

if not bloqueado and cerraduras_abiertas < 3 and (energia <= 0 or tiempo <= 0):
    if energia <= 0: print("[ ENERGIA TOTALMENTE AGOTADA! ]")
    if tiempo <= 0: print("[ TIEMPO TOTALMENTE AGOTADO! ]")
    print("[ FIN DEL JUEGO ]")