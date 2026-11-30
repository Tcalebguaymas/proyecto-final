import funciones
from conexion import crear_tabla

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    class _SinColor:
        def __getattr__(self, _name):
            return ""
    Fore = _SinColor()
    Style = _SinColor()

# Crea la tabla al iniciar
crear_tabla()

while True:
    # Bucle principal del menú
    print(f"\n{Fore.BLUE}{Style.BRIGHT}" + "Sistema de gestion de productos".upper())
    print("1. Agregar producto")
    print("2. Mostrar producto")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Reporte de stock minimo")
    print("7. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    match opcion:
        case "1":
            funciones.agregar_productos()
        case "2":
            funciones.mostrar_todos_los_productos()
        case "3":
            funciones.buscar_productos()
        case "4":
            funciones.actualizar_producto_por_id()
        case "5":
            funciones.eliminar_productos()
        case "6":
            funciones.reporte_stock_minimo()
        case "7":
            print(f"{Fore.GREEN}Saliendo del programa. ¡Hasta luego!")
            break
        case _:
            print(f"{Fore.RED}La opcion ingresada no es valida, intente de nuevo")