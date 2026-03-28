
usuario_registrado = "MarioMunoz"
clave_registrada = "Clave01"

INTENTOS_MAXIMOS = 3
CUANTA_BLOQUEADA_MENSAJE = "Cuenta Bloqueada"


# si falla 3 veces mostrar cuenta bloqueada y terminar

inicio_sesion_intento = 0
cuenta_bloqueada = False
inicio_sesion_exitoso = False

while inicio_sesion_intento < INTENTOS_MAXIMOS and not inicio_sesion_exitoso:
    nombre_usuario = input("\n Ingrese su nombre de usuario: ")
    # no puedo bloquear la cuenta de un usuario que no existe. Solo bloqueo si coincide el usuario
    # se vuelve a pedir el usuario si no coincide con el registrado
    if nombre_usuario != usuario_registrado: 
        print("\n[ usuario no encontrado ]")
        continue
    
    clave_usuario = input("\n Ingrese su contraseña: ")
    
    if nombre_usuario == usuario_registrado and clave_usuario == clave_registrada:
        inicio_sesion_exitoso = True
        inicio_sesion_intento += 1
        print(f"Intento {inicio_sesion_intento}/3 - Usuario {usuario_registrado} \n"
              f" Clave: {clave_registrada}\n"
              " Acceso concedido\n")
    else:
        inicio_sesion_intento += 1
        if inicio_sesion_intento < INTENTOS_MAXIMOS:
            print(f"Intento {inicio_sesion_intento}/3 - Usuario {usuario_registrado}\n"
              " Clave: ******\n"
              " Error: credenciales inválidas\n")
    
    if inicio_sesion_intento == INTENTOS_MAXIMOS and not inicio_sesion_exitoso:
        print(f"Intento {inicio_sesion_intento}/3 - Usuario {usuario_registrado}\n"
              " Clave: ******\n"
              " Error: credenciales inválidas\n"
              " Cuenta Bloqueada\n")
        cuenta_bloqueada = True
        

if not cuenta_bloqueada:
    desplegar_opcion = True
    menu_opcion = ""
    while desplegar_opcion:
        print("\n[ 1: Ver estado de inscripción | 2: Cambiar clave | 3: Mostrar mensaje motivacional | 4: salir ]")
        
        menu_opcion = input("\nIngrese el número de la opción que desea realizar: ")
        if menu_opcion.isdigit() and (int(menu_opcion) > 0 and int(menu_opcion) <= 4):
            opcion_numero = int(menu_opcion)
        
            if opcion_numero == 1:
             print("\nEstado Inscripción: Inscripto\n")  
            elif opcion_numero == 2:
                clave_cambiada_exito = False
                while not clave_cambiada_exito:
                    nueva_clave = input("\nPor favor, ingrese su nueva clave: ")
                    if(len(nueva_clave) < 6):
                        print("\nLa clave debe tener 6 digitos o más")      
                        continue
                    nueva_clave_confirmacion = input("\nPor favor, confirme la clave: ")   
                    if nueva_clave == nueva_clave_confirmacion:
                        print("\nClave actualizada con exito")
                        clave_cambiada_exito = True
                        clave_registrada = nueva_clave
                    else:
                        print("\nLas claves no coinciden, intentelo nuevamente")
            elif opcion_numero == 3:
                print("\nTexto Motivacional Del Dia: La vida no espera a que estés listo, se transforma cuando te movés.")
            elif opcion_numero == 4:
                print("\nCerrando Menu")
                break
        else:
            print("\n[ERROR] - Rango de opciones no vlaido. Ingrese un número entero entre 1 y 4 correspondiente a una de las opciones del menu\n")

        