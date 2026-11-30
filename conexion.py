import sqlite3

DB_NAME = "inventario.db"


def conectar():
    
    #Crea y retorna una conexión a la base de datos SQLite
    conexion = sqlite3.connect(DB_NAME)
    return conexion


def crear_tabla():
    #Crea la tabla 'productos' si aún no existe
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                categoria TEXT,
                cantidad INTEGER NOT NULL,
                precio INTEGER NOT NULL
            )
        """)

        conexion.commit()
    except sqlite3.Error as error:
        print(f"Error al crear la tabla: {error}")
    finally:
        if conexion:
            conexion.close()