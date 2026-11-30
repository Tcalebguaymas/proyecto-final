import funciones_sql

# Colores opcionales
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    class _SinColor:
        def __getattr__(self, _name):
            return ""
    Fore = _SinColor()
    Style = _SinColor()


def agregar_productos():
    # Ingresar nombre
    nombre = input("Ingrese el nombre del producto: ").lower().strip()
    while nombre == "":
        print(f"{Fore.RED}El nombre no puede estar vacio")
        nombre = input("Ingrese el nombre del producto: ").lower().strip()

    # Ingresar descripcion
    descripcion = input("Ingrese la descripcion del producto: ").lower().strip()

    # Ingresar categoria
    categoria = input("Ingrese la categoria del producto: ").lower().strip()
    while categoria == "":
        print(f"{Fore.RED}La categoria no puede estar vacia")
        categoria = input("Ingrese la categoria del producto: ").lower().strip()

    # Ingresar cantidad
    while True:
        try:
            cantidad = int(input("Ingrese el stock del producto: "))
            if cantidad < 0:
                print(f"{Fore.RED}El valor ingresado no puede ser negativo.")
                continue
            break
        except ValueError:
            print(f"{Fore.RED}El valor ingresado debe ser un numero entero")

    # Ingresar precio
    while True:
        try:
            precio = int(input("Ingrese el precio del producto: "))
            if precio <= 0:
                print(f"{Fore.RED}El precio debe ser mayor a cero")
                continue
            break
        except ValueError:
            print(f"{Fore.RED}Error: debe ingresar un numero entero")

    funciones_sql.registrar_producto(nombre, descripcion, categoria, cantidad, precio)
    print(f"{Fore.GREEN}El producto '{nombre}' ha sido agregado correctamente.")


def mostrar_productos(lista):
    # Muestra los productos en consola
    if len(lista) == 0:
        print(f"{Fore.YELLOW}No hay productos registrados todavía.")
    else:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}--- LISTA DE PRODUCTOS ---")
        for i in range(len(lista)):
            producto = lista[i]
            nombre_fmt = producto[1].capitalize() if producto[1] else "Sin nombre"
            desc_fmt = producto[2].capitalize() if producto[2] else "Sin descripcion"
            cat_fmt = producto[3].capitalize() if producto[3] else "Sin categoria"
            print(f"{Fore.GREEN}ID: {producto[0]}. Nombre: {nombre_fmt}")
            print(f"   Descripcion: {desc_fmt}")
            print(f"   Categoria: {cat_fmt}")
            print(f"   Cantidad: {producto[4]}")
            print(f"   Precio: ${producto[5]}")
            print("")


def mostrar_todos_los_productos():
    lista_productos = funciones_sql.obtener_todos_los_productos()
    mostrar_productos(lista_productos)


def buscar_productos_por_id():
    try:
        id_producto = int(input("Ingrese el id del producto: "))
        producto = funciones_sql.obtener_producto_por_id(id_producto)

        if producto:
            mostrar_productos([producto])
            return producto
        else:
            print(f"{Fore.RED}El producto no existe")
            return None
    except ValueError:
        print(f"{Fore.RED}Error: el ID debe ser un numero entero")
        return None


def buscar_productos():
    # Menú de búsqueda
    print(f"\n{Fore.CYAN}--- BUSCAR PRODUCTO ---")
    print("1. Buscar por ID")
    print("2. Buscar por nombre")
    print("3. Buscar por categoria")

    criterio = input("Seleccione una opcion: ").strip()

    match criterio:
        case "1":
            buscar_productos_por_id()
        case "2":
            busqueda = input("Ingrese el nombre del producto que desea buscar: ").lower().strip()
            while busqueda == "":
                print(f"{Fore.RED}El nombre no puede estar vacio")
                busqueda = input("Ingrese el nombre del producto que desea buscar: ").lower().strip()
            resultados = funciones_sql.buscar_productos_por_nombre(busqueda)
            mostrar_productos(resultados)
        case "3":
            busqueda = input("Ingrese la categoria que desea buscar: ").lower().strip()
            while busqueda == "":
                print(f"{Fore.RED}La categoria no puede estar vacia")
                busqueda = input("Ingrese la categoria que desea buscar: ").lower().strip()
            resultados = funciones_sql.buscar_productos_por_categoria(busqueda)
            mostrar_productos(resultados)
        case _:
            print(f"{Fore.RED}La opcion ingresada no es valida")


def actualizar_producto_por_id():
    # Edita un campo del producto
    producto = buscar_productos_por_id()

    if producto:
        print("\nCampos para actualizar:")
        print("1. Actualizar nombre")
        print("2. Actualizar descripcion")
        print("3. Actualizar categoria")
        print("4. Actualizar cantidad")
        print("5. Actualizar precio")

        opcion = input("Seleccione la opcion deseada: ").strip()

        match opcion:
            case "1":
                nombre = input("Ingrese el nuevo nombre del producto: ").lower().strip()
                while nombre == "":
                    print(f"{Fore.RED}El nombre no puede estar vacio")
                    nombre = input("Ingrese el nuevo nombre del producto: ").lower().strip()
                funciones_sql.actualizar_nombre(producto[0], nombre)
                print(f"{Fore.GREEN}El nombre del producto ha sido actualizado")

            case "2":
                descripcion = input("Ingrese la descripcion del producto: ").lower().strip()
                funciones_sql.actualizar_descripcion(producto[0], descripcion)
                print(f"{Fore.GREEN}La descripcion del producto ha sido actualizada")

            case "3":
                categoria = input("Ingrese la categoria del producto: ").lower().strip()
                while categoria == "":
                    print(f"{Fore.RED}La categoria no puede estar vacia")
                    categoria = input("Ingrese la categoria del producto: ").lower().strip()
                funciones_sql.actualizar_categoria(producto[0], categoria)
                print(f"{Fore.GREEN}La categoria del producto ha sido actualizada")

            case "4":
                while True:
                    try:
                        cantidad = int(input("Ingrese el stock del producto: "))
                        if cantidad < 0:
                            print(f"{Fore.RED}El valor ingresado no puede ser negativo.")
                            continue
                        break
                    except ValueError:
                        print(f"{Fore.RED}El valor ingresado debe ser un numero entero")
                funciones_sql.actualizar_cantidad(producto[0], cantidad)
                print(f"{Fore.GREEN}La cantidad del producto ha sido actualizada")

            case "5":
                while True:
                    try:
                        precio = int(input("Ingrese el precio del producto: "))
                        if precio <= 0:
                            print(f"{Fore.RED}El precio debe ser mayor a cero")
                            continue
                        break
                    except ValueError:
                        print(f"{Fore.RED}Error: debe ingresar un numero entero")
                funciones_sql.actualizar_precio(producto[0], precio)
                print(f"{Fore.GREEN}El precio del producto ha sido actualizado")

            case _:
                print(f"{Fore.RED}La opcion ingresada no es valida")


def eliminar_productos():
    # Elimina por id previa confirmación
    try:
        id_producto = int(input("Ingrese el id del producto que desea eliminar: "))

        if id_producto <= 0:
            print(f"{Fore.RED}Error: el ID debe ser numero entero positivo")
            return

        producto = funciones_sql.obtener_producto_por_id(id_producto)

        if not producto:
            print(f"{Fore.RED}El producto no existe.")
            return

        confirmacion = input(f"Confirma eliminar {producto[1].capitalize()} (s/n): ").lower().strip()

        if confirmacion != "s":
            print(f"{Fore.YELLOW}Eliminacion cancelada")
            return

        if funciones_sql.eliminar_producto_por_id(id_producto):
            print(f"{Fore.GREEN}El producto '{producto[1].capitalize()}' ha sido eliminado")
        else:
            print(f"{Fore.RED}No se pudo eliminar el producto")
    except ValueError:
        print(f"{Fore.RED}Error: el ID debe ser un numero entero")


def reporte_stock_minimo():
    # Reporte de stock bajo
    while True:
        try:
            limite = int(input("Ingrese el limite de cantidad: "))
            if limite < 0:
                print(f"{Fore.RED}El limite no puede ser negativo")
                continue
            break
        except ValueError:
            print(f"{Fore.RED}Error: el numero debe ser entero")

    productos = funciones_sql.obtener_productos_bajo_stock(limite)

    if not productos:
        print(f"{Fore.YELLOW}No hay productos con cantidad igual o inferior a {limite}")
    else:
        print(f"\n{Fore.CYAN}--- REPORTE DE STOCK (CANTIDAD <= {limite}) ---")
        mostrar_productos(productos)