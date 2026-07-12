def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")


def validar_codigo(codigo):
    return codigo.strip() != ""

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def validar_talla(talla):
    return talla.strip() != ""

def validar_color(color):
    return color.strip() != ""

def validar_material(material):
    return material.strip() != ""

def validar_es_unisex(valor):
    valor = valor.strip().lower()
    return valor == "s" or valor == "n"

def validar_precio(valor):
    try:
        return int(valor) > 0
    except ValueError:
        return False

def validar_unidades(valor):
    try:
        return int(valor) >= 0
    except ValueError:
        return False

def buscar_codigo(codigo, d_prendas):
    codigo = codigo.strip().upper()
    for clave in d_prendas:
        if clave.upper() == codigo:
            return True
    return False

def unidades_categoria(categoria, d_prendas, d_bodega):
    total = 0
    categoria = categoria.strip().lower()

    for codigo in d_prendas:
        if d_prendas[codigo][1].strip().lower() == categoria:
            total += d_bodega[codigo][1]

    print(f"El total de unidades disponibles es: {total}")

def buscar_precio(pmin, pmax, d_prendas, d_bodega):
    encontradas = []

    for codigo in d_bodega:
        precio = d_bodega[codigo][0]
        unidades = d_bodega[codigo][1]

        if precio >= pmin and precio <= pmax and unidades != 0:
            encontradas.append(f"{d_prendas[codigo][0]}--{codigo}")

    encontradas.sort()

    if len(encontradas) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print(f"Las prendas encontradas son: {encontradas}")


def actualizar_precio(codigo, nuevo_precio, d_prendas, d_bodega):
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, d_prendas):
        d_bodega[codigo][0] = nuevo_precio
        return True

    return False


def agregar_prenda(codigo, nombre, categoria, talla, color, material,es_unisex, precio, unidades, d_prendas, d_bodega):

    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, d_prendas):
        return False

    d_prendas[codigo] = [
        nombre.strip(),
        categoria.strip(),
        talla.strip(),
        color.strip(),
        material.strip(),
        es_unisex
    ]

    d_bodega[codigo] = [precio, unidades]
    return True


def eliminar_prenda(codigo, d_prendas, d_bodega):
    codigo = codigo.strip().upper()

    if buscar_codigo(codigo, d_prendas):
        del d_prendas[codigo]
        del d_bodega[codigo]
        return True

    return False


def main():
    prendas = {
        "S001": ["Polera Basica", "polera", "M", "negro", "algodon", True],
        "S002": ["Jeans Slim", "pantalon", "L", "azul", "denim", False],
        "S003": ["Chaqueta Urban", "chaqueta", "M", "gris", "poliester", True],
        "S004": ["Vestido Sol", "vestido", "S", "rojo", "lino", False],
        "S005": ["Poleron Cozy", "poleron", "XL", "verde", "algodon", True],
        "S006": ["Camisa Formal", "camisa", "M", "blanco", "algodon", False]
    }

    bodega = {
        "S001": [7990, 12],
        "S002": [19990, 0],
        "S003": [29990, 3],
        "S004": [24990, 6],
        "S005": [17990, 8],
        "S006": [14990, 2]
    }

    menu_activo = True

    while menu_activo:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese categoria a consultar: ")
            unidades_categoria(categoria, prendas, bodega)

        elif opcion == 2:
            while True:
                try:
                    pmin = int(input("Ingrese precio minimo: "))
                    pmax = int(input("Ingrese precio maximo: "))

                    if pmin >= 0 and pmax >= 0 and pmin <= pmax:
                        break

                    print("Debe ingresar un rango valido")

                except ValueError:
                    print("Debe ingresar valores enteros")

            buscar_precio(pmin, pmax, prendas, bodega)

        elif opcion == 3:
            continuar = "s"

            while continuar == "s":
                codigo = input("Ingrese codigo de la prenda: ")
                nuevo_precio = input("Ingrese nuevo precio: ")

                while not validar_precio(nuevo_precio):
                    print("El precio debe ser un entero mayor que cero")
                    nuevo_precio = input("Ingrese nuevo precio: ")

                if actualizar_precio(
                        codigo, int(nuevo_precio), prendas, bodega):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")

                continuar = input("Desea actualizar otro precio? (s/n): ").strip().lower()

                while not validar_es_unisex(continuar):
                    print("Debe ingresar s o n")
                    continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        elif opcion == 4:
            codigo = input("Ingrese codigo de la prenda: ")
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoria: ")
            talla = input("Ingrese talla: ")
            color = input("Ingrese color: ")
            material = input("Ingrese material: ")
            unisex = input("Es unisex? (s/n): ")
            precio = input("Ingrese precio: ")
            unidades = input("Ingrese unidades: ")

            if not validar_codigo(codigo):
                print("El codigo no puede estar vacio")

            elif not validar_nombre(nombre):
                print("El nombre no puede estar vacio")

            elif not validar_categoria(categoria):
                print("La categoria no puede estar vacia")

            elif not validar_talla(talla):
                print("La talla no puede estar vacua")

            elif not validar_color(color):
                print("El color no puede estar vacio")

            elif not validar_material(material):
                print("El material no puede estar vacio")

            elif not validar_es_unisex(unisex):
                print("Debe ingresar s o n")

            elif not validar_precio(precio):
                print("El precio debe ser un entero mayor que cero")

            elif not validar_unidades(unidades):
                print("Las unidades deben ser un entero mayor o igual a cero")

            else:
                es_unisex = unisex.strip().lower() == "s"

                resultado = agregar_prenda(
                    codigo,
                    nombre,
                    categoria,
                    talla,
                    color,
                    material,
                    es_unisex,
                    int(precio),
                    int(unidades),
                    prendas,
                    bodega
                )

                if resultado:
                    print("Prenda agregada")
                else:
                    print("El codigo ya existe")

        elif opcion == 5:
            codigo = input("Ingrese codigo de la prenda: ")

            if eliminar_prenda(codigo, prendas, bodega):
                print("Prenda eliminada")
            else:
                print("El codigo no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            menu_activo = False


main()