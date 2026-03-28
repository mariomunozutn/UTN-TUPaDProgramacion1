
nombre_cliente = ""
cantidad_productos = ""
# solo se deben permitir letras
es_nombre_valido = False
# solo se deben permitir números enteros positivos
es_cantidad_valida = False

# se ejecuta si alguno de las 2 entradas es falsa. El valor por defecto es False y ambas están negadas en la primera iteracion
while not es_nombre_valido or not es_cantidad_valida:
    

    # El valor de la flag es Flase por defecto en la primera iteracion, debido a la negacion se ejecutará las veces que sea necesario hasta que 
    # el nombre ingresado sea valido
    
    # CASO 1: Si la primera vez el nombre ingresado es valido la flag se cambia a true, entonces si el while se vuelve a ejecutar por segunda
    # vez para pedir una cantidad de productos validos este if no se volverá a ejecutar, ya que la vez anterior un nombre valido fue cargado.
    
    # CASO2 : Por otro lado si la primera vez que el if se ejecuta el nombre ingresado no es invalido este if se ejecutara las veces que sea necesario
    # antes de pedir el numero de productos a comprar
    if not es_nombre_valido :
        # aqui hibiera usado la funcio .trim() para eliminar espacios. Pero no se si esta permitido.
        nombre_cliente = input("Por favor, ingrese su nombre: ")
        if nombre_cliente.isalpha():
           es_nombre_valido = True 
        else:
            print("\n [ ERROR ] - Nombre no valido. Solo se admiten letras, sin espacios ni caracteres especiales\n")
            continue
    else:
        es_nombre_valido = True
 
    es_cantidad_valida = cantidad_productos.isdigit() and cantidad_productos != "0";
    
     # Por defecto el valor de la flag es False, debido a que esta negada se ejecutara hasta que se ingrese un numero de productos a comprar que sea valido.
    if not es_cantidad_valida:
        cantidad_productos = input("Por favor, ingrese la cantidad de productos a comprar: ")
        if cantidad_productos.isdigit() and cantidad_productos != "0":
           es_cantidad_valida = True
        else:
            if(cantidad_productos == "0" ):  print("\nLa cantidad ingresada no puede ser cero.\n")
            else: print("\nEl valor ingresado no es válido. Solo se admiten números. No se admiten espacios ni caracteres especiales\n") 
            continue
    else:
        es_cantidad_valida = True
        
total_con_descuento = 0.0
total_sin_descuento = 0.0
ahorro_total = 0.0
promedio_con_descuento = 0.0
promedio_sin_descuento = 0.0

cantidad_productos_int = int(cantidad_productos);
for producto_numero in range(1, cantidad_productos_int + 1):
    print(f"\n[ Cargando producto número {producto_numero} ]")
    precio_valido = False
    precio_producto = ""
    while not precio_valido:
        precio_producto = input(f"\nPor favor. Ingrese el precio del producto número {producto_numero}: ")
        # el precio del producto no puede ser 0. Además debe ser un precio valido
        if precio_producto.isdigit() and precio_producto != "0":
            precio_valido = True
        else:
            print("\n [ ERROR ] - Precio de producto no valido. Solo se admiten enteros positivos. No se admiten espacio y caracteres espceciales\n")
            continue
        
    parametro_descuento_valido = False
    #tiene_decuento = False
    
    while not parametro_descuento_valido:
        indicador_descuento = input(f"\n¿El producto número {producto_numero} tiene descuento del 10%? "
        "Escriba S si el producto tiene descuento, escriba N de lo contrario: "
                                    ).upper()
        if indicador_descuento != "N" and indicador_descuento != "S":
            continue
        
        if indicador_descuento == "S": 
            #tiene_decuento = True
            # calcular el total con descuento. Por cada producto se suma el 90% del precio
            total_con_descuento += float(precio_producto) * 0.9
            ahorro_total += float(precio_producto) * 0.1
        else:
            total_con_descuento += float(precio_producto)
        
        total_sin_descuento += float(precio_producto)
        parametro_descuento_valido = True
        
    promedio_con_descuento = total_con_descuento / int(cantidad_productos)
    promedio_sin_descuento = total_sin_descuento / int(cantidad_productos)
        

print(f"Cliente: {nombre_cliente} \nCantidad de productos: {cantidad_productos}")
print(f"Precio total sin descuento: {total_sin_descuento}")
print(f"Precio total con descuentos: {total_con_descuento}")
print(f"Ahorro total: {ahorro_total}")
print(f"Promedio por producto con descuento: {promedio_con_descuento:.2f}")
print(f"Promedio por producto sin descuento: {promedio_sin_descuento:.2f}")