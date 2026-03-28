nombre_operador = ""
nombre_operador_valido = False

TURNOS_DELIMITADOR = " "
LUNES_CANTIDAD_TURNOS = 4
MARTES_CANTIDAD_TUNROS = 3
turnos_pacientes_lunes = ""
lunes_turnos_disponibles = 4
lunes_turnos_reservados = 0
turnos_pacientes_martes = ""
martes_turnos_disponibles = 3
martes_turnos_reservados = 0

while not nombre_operador_valido:
    nombre_operador = input("\nPor favor, ingrese su nombre de operador: ")
    
    if nombre_operador.isalpha():
        nombre_operador_valido = True
    else:
        print("[ERROR] - Nombre de operador no valido, solo se admiten letras.")
        continue
    
    desplegar_menu = True
    while desplegar_menu:
        print("\n[ SISTEMA DE TURNOS - MENÚ PRINCIPAL ]")
        print("[ 1: Reservar turno | 2: Cancelar turno | 3: Ver agenda del día | 4: Ver resumen general  5: Cerrar sistema ]")
        
        opcion_menu = input("\nPor favor, seleccione una opción del menú principal indicando el número correspondiente: ")
        if not opcion_menu.isdigit() or not (int(opcion_menu) > 0 and int(opcion_menu) <= 5):
            print(f"\n[ ERROR ] '{opcion_menu}' no es un número válido. Por favor, ingrese solo dígitos correspondiente a los opcinoes del menú")
            continue
        
        if opcion_menu == "1":
            
            ## submenu de dias
            dia_valido = False
            while not(dia_valido):
                print("\n[ DISPONIBILIDAD DE TURNOS - RESERVAR TURNO]")
                print("[ 1: Lunes | 2: Martes  ]")
                
                opcion_menu = input("\nPor favor, seleccione un dia con su numero correspondiente para sacar un turno: ")
                if not opcion_menu.isdigit() or not (int(opcion_menu) > 0 and int(opcion_menu) <= 2):
                    print("\n[ ERROR ] - Error al reservar turno"
                          "\n[ ERROR ] - Opciones de submenu fuera de rango. Elija una opcion de submenu valida entre 1 y 2")
                    continue
                else: dia_valido = True
                
                #LUNES
                if opcion_menu == "1":
                    nombre_paciente_valido = False
                    nombre_paciente = ""
                    while not(nombre_paciente_valido):
                        nombre_paciente = input("[ Registre un turno con el nombre del paciente ] - Escriba el nombre del paciente: ")
                        
                        if not nombre_paciente.isalpha():
                            print("\n[ ERROR ] - El nombre del paciente no es valido, solo se permiten letras. Intentelo nuevamente")
                            continue
                        else: nombre_paciente_valido = True
                        
                    # si el string no tiene nada entonces guardammos el primer paciente
                    if len(turnos_pacientes_lunes) == 0:
                        turnos_pacientes_lunes = nombre_paciente + TURNOS_DELIMITADOR
                        lunes_turnos_reservados += 1
                    else:
                        # Si el string no esta vacio entonces contruirmos cada palraba
                        # interar sobre cada letra hsta construir cada palabra
                        paciente_encontrado = ""
                        ya_existe = False
                        for letter in turnos_pacientes_lunes:
                            # si se encuentra un delimitador se comprueba que el paciente no tenga un turno reservado
                            if letter == TURNOS_DELIMITADOR:
                                if paciente_encontrado == nombre_paciente:
                                    ya_existe = True
                                paciente_encontrado = ""
                            else:
                                # contruir nombre del paciente
                                paciente_encontrado = paciente_encontrado + letter

                        if ya_existe:
                            print(f"[ AVISO ] - EL paciente {nombre_paciente} ya tiene un turno reservado para el dia Lunes")
                        elif lunes_turnos_reservados >= lunes_turnos_disponibles:
                            print(f"[ AVISO] - Todos los turnos del dia lunes han sido reservados {lunes_turnos_reservados}/{lunes_turnos_disponibles}")
                        else:
                            # guardar nuevo paciente
                            turnos_pacientes_lunes = turnos_pacientes_lunes + nombre_paciente + TURNOS_DELIMITADOR 
                            lunes_turnos_reservados += 1

                # MARTES                      
                if opcion_menu == "2":
                    nombre_paciente_valido = False
                    nombre_paciente = ""
                    while not(nombre_paciente_valido):
                        nombre_paciente = input("[ Registre un turno con el nombre del paciente ] - Escriba el nombre del paciente: ")
                        
                        if not nombre_paciente.isalpha():
                            print("\n[ ERROR ] - El nombre del paciente no es valido, solo se permiten letras. Intentelo nuevamente")
                            continue
                        else: nombre_paciente_valido = True
                        
                    # si el string no tiene nada entonces guardammos el primer paciente
                    if len(turnos_pacientes_martes) == 0:
                        turnos_pacientes_martes = nombre_paciente + TURNOS_DELIMITADOR
                        martes_turnos_reservados += 1
                    else:
                        # Si el string no esta vacio entonces contruirmos cada palraba
                        # interar sobre cada letra hsta construir cada palabra
                        paciente_encontrado = ""
                        ya_existe = False
                        for letter in turnos_pacientes_martes:
                            # si se encuentra un delimitador se comprueba que el paciente no tenga un turno reservado
                            if letter == TURNOS_DELIMITADOR:
                                if paciente_encontrado == nombre_paciente:
                                    ya_existe = True
                                paciente_encontrado = ""
                            else:
                                # contruir nombre del paciente
                                paciente_encontrado = paciente_encontrado + letter

                        if ya_existe:
                            print(f"[ AVISO ] - EL paciente {nombre_paciente} ya tiene un turno reservado para el dia Martes")
                        elif martes_turnos_reservados >= martes_turnos_disponibles:
                            print(f"[ AVISO] - Todos los turnos del dia martes han sido reservados {martes_turnos_reservados}/{martes_turnos_disponibles}")
                        else:
                            # guardar nuevo paciente
                            turnos_pacientes_martes = turnos_pacientes_martes + nombre_paciente + TURNOS_DELIMITADOR 
                            martes_turnos_reservados += 1

                else: None
            
        elif opcion_menu == "2":
             ## submenu de dias
            dia_valido = False
            while not(dia_valido):
                print("\n[ TURNOS RESERVADOS - CANCELAR TURNO ]")
                print("[ 1: Lunes | 2: Martes  ]")
                
                opcion_menu = input("Por favor, seleccione un dia: ")
                if not opcion_menu.isdigit() or not (int(opcion_menu) > 0 and int(opcion_menu) <= 2):
                    print("[ ERROR ] - Error al seleccionar dia\n"
                          "[ ERROR ] - Opciones de submenu fuera de rango. Elija una opcion de submenu valida entre 1 y 2")
                    continue
                else: dia_valido = True
                
                #LUNES
                if opcion_menu == "1":
                    
                    if len(turnos_pacientes_lunes) == 0:
                        print("[ No hay turnos reservados para el dia Lunes ]")
                        break
                    
                    nombre_paciente_valido = False
                    nombre_paciente = ""
                    while not(nombre_paciente_valido):
                        
                        nombre_paciente = input("[ Elimine un turno usando el nombre del paciente ] - Escriba el nombre del paciente: ")
                        
                        if not nombre_paciente.isalpha():
                            print("[ ERROR ] - El nombre del paciente no es valido, solo se permiten letras. Intentelo nuevamente")
                            continue
                        else: nombre_paciente_valido = True
                    
                    paciente_encontrado = ""
                    acutalizacion_turnos = ""
                    turno_eliminado = False
                    for letter in turnos_pacientes_lunes:
                        # por cada iteración va contruyendo el nombre de un paciente.
                        # se detiene cuando encuentra un " " ya que es el delimitador entre pacientes
                        if letter != " ":
                            paciente_encontrado = paciente_encontrado + letter
                            
                        # se ejecuta si letter es igual a delimitador, o sea letter == " "
                        if letter == TURNOS_DELIMITADOR: 
                            if paciente_encontrado != nombre_paciente:
                                acutalizacion_turnos = acutalizacion_turnos +  paciente_encontrado + TURNOS_DELIMITADOR  
                                
                            if  paciente_encontrado == nombre_paciente: 
                                turno_eliminado = True
                                lunes_turnos_reservados -= 1
                            
                            paciente_encontrado = ""  # para no acumular el valor de la cadena aterior
                            
                    turnos_pacientes_lunes = acutalizacion_turnos
                    if turno_eliminado:
                        print(f"El turno del paciene {nombre_paciente} ha sido eliminado de la lista de turnos del dia lunes")
                    else:
                        print(f"No se ha encontrado un turno que eliminar. Verifique que ha ingresado correctamente el nombre del paciente")

                #MARTES
                if opcion_menu == "2":
                    
                    if len(turnos_pacientes_martes) == 0:
                        print("[ No hay turnos reservados para el dia Martes ]")
                        break
                    
                    nombre_paciente_valido = False
                    nombre_paciente = ""
                    while not(nombre_paciente_valido):
                        
                        nombre_paciente = input("Por favor, ingerse  el nombre del paciente: ")
                        
                        if not nombre_paciente.isalpha():
                            print("El nombre del paciente no es valido, solo se permiten letras. Intentelo nuevamente")
                            continue
                        else: nombre_paciente_valido = True
                    
                    paciente_encontrado = ""
                    acutalizacion_turnos = ""
                    turno_eliminado = False
                    for letter in turnos_pacientes_martes:
                        # por cada iteración va contruyendo el nombre de un paciente.
                        # se detiene cuando encuentra un " " ya que es el delimitador entre pacientes
                        if letter != " ":
                            paciente_encontrado = paciente_encontrado + letter
                            
                        # se ejecuta si letter es igual a delimitador, o sea letter == " "
                        if letter == TURNOS_DELIMITADOR: 
                            if paciente_encontrado != nombre_paciente:
                                acutalizacion_turnos = acutalizacion_turnos +  paciente_encontrado + TURNOS_DELIMITADOR  
                                
                            if  paciente_encontrado == nombre_paciente: 
                                turno_eliminado = True
                                martes_turnos_reservados -= 1
                            
                            paciente_encontrado = ""  # para no acumular el valor de la cadena aterior
                            
                    turnos_pacientes_martes = acutalizacion_turnos
                    if turno_eliminado:
                        print(f"El turno del paciene {nombre_paciente} ha sido eliminado de la lista de turnos del dia Martes")
                    else:
                        print(f"No se ha encontrado un turno que eliminar. Verifique que ha ingresado correctamente el nombre del paciente")

        elif opcion_menu == "3":
            dia_valido = False
            while not(dia_valido):
                print("\n--- VER LOS TURNOS DE CADA DIA---\n"
                     "1: Lunes | 2: Martes \n")
                
                opcion_menu = input("Por favor, seleccione un dia: ")
                if not opcion_menu.isdigit() or not (int(opcion_menu) > 0 and int(opcion_menu) <= 2):
                    print("[ ERROR ] - Error al seleccionar dia\n"
                          "[ ERROR ] - Opciones de submenu fuera de rango. Elija una opcion de submenu valida entre 1 y 2")
                    continue
                else: dia_valido = True
                
                paciente = ""
                turno_numero = 0
                agenda_del_dia = ""
                if opcion_menu == "1":
                    for letter in(turnos_pacientes_lunes):
                        if letter != " ":
                            paciente = paciente + letter 
                        
                        if letter == TURNOS_DELIMITADOR and paciente.isalpha():
                            turno_numero += 1
                            agenda_del_dia = "\n" + agenda_del_dia + str(turno_numero) + "_ " + paciente + "\n"
                            paciente = ""
                         
                if opcion_menu == "2":
                    for letter in(turnos_pacientes_martes):
                        if letter != " ":
                            paciente = paciente + letter 
                        
                        if letter == TURNOS_DELIMITADOR and paciente.isalpha():
                            turno_numero += 1
                            agenda_del_dia = "\n" + agenda_del_dia + str(turno_numero) + "_ " + paciente + "\n"
                            paciente = ""
                
                if opcion_menu == "1":
                    if LUNES_CANTIDAD_TURNOS == lunes_turnos_reservados:
                       print(f"---- AGENDA DEL DIA LUNES ---- {agenda_del_dia}")
                    else:
                        for incremento in range(1, (LUNES_CANTIDAD_TURNOS - lunes_turnos_reservados) + 1):
                            agenda_del_dia = "\n" + agenda_del_dia + str(lunes_turnos_reservados + incremento) + "_ " + "Libre" + "\n"
                        print(f"---- AGENDA DEL DIA LUNES ---- {agenda_del_dia}")    
                         
                
                if opcion_menu == "2":
                    if MARTES_CANTIDAD_TUNROS == martes_turnos_reservados:
                       print(f"---- AGENDA DEL DIA MARTES ---- {agenda_del_dia}")
                    else:
                        for incremento in range(1, (MARTES_CANTIDAD_TUNROS - martes_turnos_reservados) + 1):
                            agenda_del_dia = "\n" + agenda_del_dia + str(martes_turnos_reservados + incremento) + "_ " + "Libre" + "\n"
                        print(f"---- AGENDA DEL DIA MARTES ---- {agenda_del_dia}")   
        
        elif opcion_menu == "4":
            resumen_general_plantilla = ""
            #si el lunes tiene más turnos reservados
            if lunes_turnos_reservados > martes_turnos_reservados:
                resumen_general_plantilla = f"[ Día con más reservas de turnos ]\n - Lunes\n - Número de turnos reservados {lunes_turnos_reservados}"
            # si ambos dias tiene la misma cantidad de turnos reservados
            elif lunes_turnos_reservados == martes_turnos_reservados:
                resumen_general_plantilla =  f"[ Día con más reservas de turnos ]\n - Lunes\n - Número de turnos reservados {lunes_turnos_reservados}\n - Martes\n - Número de turnos reservados {martes_turnos_reservados}"                  
            # si el martes tiene más turnos reservados
            else:
                resumen_general_plantilla =  f"[ Día con más reservas de turnos ]\n - Martes\n - Número de turnos reservados {martes_turnos_reservados}"
                
                
            resumen_general_plantilla =  resumen_general_plantilla
            print(resumen_general_plantilla)
            print(f"\n[ TURNOS OCUPADO Y DISPONIBLES POR DIA ]")
            print(f"| Turnos ocupados el Lunes: {lunes_turnos_reservados}  | Turnos libres el Lunes: {LUNES_CANTIDAD_TURNOS - lunes_turnos_reservados}")
            print(f"| Turnos ocupados el Martes: {martes_turnos_reservados} | Turnos libres el Martes: {MARTES_CANTIDAD_TUNROS - martes_turnos_reservados}")
        
        elif opcion_menu == "5":
            print("[ Cerrando sistema... ]") 
            break
        
        