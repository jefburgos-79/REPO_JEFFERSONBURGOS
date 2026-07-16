productos = {
    'M001': ['Alimento Premium', 'comida', 'Dog Plus', 10, True, False],
    'M002': ['Arena Algomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
}

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}


def validar_codigo(codigo, dic_productos):
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio == "":
        return False
    if codigo_limpio in dic_productos:
        return False
    return True


def buscar_codigo(codigo):
    return codigo.strip().upper() in productos


def leer_opcion():
    try:
        opc = int(input("Ingrese opcion: "))
        if opc <= 0 or opc > 6:
            print("Debe seleccionar una opcion valida")
            return None
        return opc
    except ValueError:
        print("Debe seleccionar una opcion valida")
        return None


def unidades_por_categoria(productos, stock):
    categoria_buscada = input("Ingrese la categoria a buscar: ").strip().lower()
    if categoria_buscada == "":
        print("Ingrese un nombre que no este vacio")
        return

    unidades_categoria = 0
    encontrado = False

    for codigo, datos_producto in productos.items():
        if datos_producto[1].strip().lower() == categoria_buscada:
            encontrado = True
            unidades_categoria += stock[codigo][1]

    if encontrado:
        print(f"Total unidades en la categoria '{categoria_buscada}': {unidades_categoria}")
    else:
        print("No se encontraron productos en esa categoria.")


def busqueda_precio(p_min, p_max):
    if p_min <= 0 or p_min > p_max:
        print("Ingrese un numero mayor a cero y que el precio minimo no sea mayor al precio maximo")
        return

    resultados = []
    for codigo, datos_stock in stock.items():
        precio = datos_stock[0]
        if p_min <= precio <= p_max:
            nombre = productos[codigo][0]
            resultados.append(f"{nombre} -- {codigo}")

    if resultados:
        print("Los productos encontrados son:")
        for r in resultados:
            print(r)
    else:
        print("No se encontraron productos en ese rango de precios.")


def actualizar_precio():
    codigo = input("Ingrese el codigo del producto a actualizar: ").strip().upper()
    if buscar_codigo(codigo):
        try:
            nuevo_precio = int(input("Ingrese el nuevo precio: "))
            if nuevo_precio > 0:
                stock[codigo][0] = nuevo_precio
                print("Precio actualizado con exito")
            else:
                print("El precio debe ser mayor a cero")
        except ValueError:
            print("Precio invalido")
    else:
        print("El codigo ingresado no existe")


def agregar_producto():
    codigo = input("Ingrese el codigo del nuevo producto: ").strip().upper()
    if not validar_codigo(codigo, productos):
        print("El codigo ya existe o no es valido")
        return

    nombre = input("Ingrese el nombre del nuevo producto: ")
    categoria = input("Ingresa la categoria del nuevo producto: ")
    marca = input("Ingresa la marca del nuevo producto: ")
    try:
        peso_kg = float(input("Ingresa el peso del nuevo producto (kg): "))
        es_importado = input("¿El producto nuevo es importado? (s/n): ").strip().lower() == 's'
        es_para_cachorro = input("¿El producto nuevo es para cachorro? (s/n): ").strip().lower() == 's'
        precio = int(input("Ingrese el precio del nuevo producto: "))
        unidades = int(input("Ingrese el numero de unidades del nuevo producto: "))

        productos[codigo] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
        stock[codigo] = [precio, unidades]
        print("Producto agregado con exito")
    except ValueError:
        print("Error en el formato de los datos numericos")


def eliminar_producto():
    codigo_eliminar = input("Ingrese el codigo que quiere eliminar: ").strip().upper()
    if buscar_codigo(codigo_eliminar):
        del productos[codigo_eliminar]
        del stock[codigo_eliminar]
        print("El producto fue encontrado y eliminado con exito")
    else:
        print("El codigo que ingreso no existe")


while True:
    print("============ MENÚ PRINCIPAL ==============")
    print("1. Unidades por categoria")
    print("2. Busqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=============================================")

    opcion = leer_opcion()

    if opcion == 1:
        unidades_por_categoria(productos, stock)
    elif opcion == 2:
        try:
            p_min = int(input("Ingrese el precio minimo: "))
            p_max = int(input("Ingrese el precio maximo: "))
            busqueda_precio(p_min, p_max)
        except ValueError:
            print("Debe ingresar valores numericos validos")
    elif opcion == 3:
        actualizar_precio()
    elif opcion == 4:
        agregar_producto()
    elif opcion == 5:
        eliminar_producto()
    elif opcion == 6:
        print("Programa Finalizado")
        break
