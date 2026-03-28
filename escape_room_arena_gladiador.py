# inicialización de variables estaticas

vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3
gladiador_golpe_base = 15 # daño base
enemigo_golpe_base = 12
turno_gladiador = True

# contantes 
MENU_GLADIADOR = "| 1. Ataque Pesado | 2. Ráfaga Veloz | 3. Curar"


# configurando el nombre del gladiador
nombre_gladiador = ""
nombre_gladidador_valido = False
while not(nombre_gladidador_valido):
    nombre_gladiador = input("\nPor favor. Configure el nombre de su gladidador: ")
    
    if nombre_gladiador.isalpha():
        nombre_gladidador_valido = True
    else:
        print("\n[ ERROR ] - El nombre del gladiador no es valido, solo se permiten letras: \n")
        
# CICLO DE COMBATE

while vida_gladiador > 0 and vida_enemigo > 0:
    # turno gladiador
    if (turno_gladiador):
        jugadores_informacion = f"\n[ HP {nombre_gladiador}: {vida_gladiador}/100 |  HP ENEMIGO: {vida_enemigo}/100]\n"
        print(jugadores_informacion)
        
        menu_opcion_valida = False
        menu_opcion_elegida = ""
        while not(menu_opcion_valida):
            print(MENU_GLADIADOR)
            menu_opcion_elegida = input("\nSeleccione una opción del menú: ")
            if menu_opcion_elegida.isdigit() and int(menu_opcion_elegida) >= 1 and int(menu_opcion_elegida) <= 3:
                menu_opcion_valida = True
            else:
                print("\n[ ERROR ] - Opcion de menú no valida. Debe elegir un número entre 1 y 3 correspondiente a alguna de las opciones\n")
        
        if menu_opcion_elegida == "1":
            
            # golpe critico
            if vida_enemigo < 20:
                poder_ataque = gladiador_golpe_base * 1.5
                vida_enemigo = vida_enemigo - poder_ataque 
                print(f"\n[ ¡Atacaste al enemigo por {poder_ataque } puntos de daño! ]\n")
            else:
                # golpe normal 
                vida_enemigo = vida_enemigo - gladiador_golpe_base
                print(f"\n[ ¡Atacaste al enemigo por {gladiador_golpe_base} puntos de daño! ]\n")
            turno_gladiador = False
                
        elif menu_opcion_elegida == "2":
            # serie de 3 golpes rapidos
            for ataque_numero in range(3):
                vida_enemigo -= 5
                print(f"\n[ Golpe conectador por 5 de daño ]\n")
            turno_gladiador = False
        
        elif menu_opcion_elegida == "3":
            if pociones_vida > 0:
                # no se puede sumar más de 100 de vida
                vida_gladiador += 30
                if vida_gladiador > 100:
                    vida_gladiador = 100
                pociones_vida -= 1
                    
                    
            else:
                print("\n[ ¡No te quedan pociones!]\n")
            turno_gladiador = False
            
    if not(turno_gladiador) and vida_enemigo > 0:
        vida_gladiador -= enemigo_golpe_base
        print("\n[ ¡El enemigo de ataco por 12 puntos de daño!]\n")
        turno_gladiador = True
            
            
if vida_gladiador > 0:
    print(f"[ ¡VICTORIA! {nombre_gladiador}. Has ganado la batalla ]")
    print("[ -- FIN DLE JUEGO --]")
else:
    print("[ ¡DERROTA! - Has caído en combate]")
    print("[ -- FIN DLE JUEGO --]")