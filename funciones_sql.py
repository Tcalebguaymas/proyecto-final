from conexion import conectar


def registrar_producto(nombre, descripcion, categoria, cantidad, precio):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO productos (nombre, descripcion, categoria, cantidad, precio)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, categoria, cantidad, precio))

        conexion.commit()
    except Exception as error:
        print(f"Error al registrar el producto: {error}")
    finally:
        if conexion:
            conexion.close()


def obtener_producto_por_id(id_producto):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
        return cursor.fetchone()
    except Exception as error:
        print(f"Error al buscar el producto: {error}")
        return None
    finally:
        if conexion:
            conexion.close()


def buscar_productos_por_nombre(nombre):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE LOWER(nombre) LIKE LOWER(?)
            ORDER BY id ASC
        """, (f"%{nombre}%",))
        return cursor.fetchall()
    except Exception as error:
        print(f"Error al buscar productos por nombre: {error}")
        return []
    finally:
        if conexion:
            conexion.close()


def buscar_productos_por_categoria(categoria):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE LOWER(categoria) LIKE LOWER(?)
            ORDER BY id ASC
        """, (f"%{categoria}%",))
        return cursor.fetchall()
    except Exception as error:
        print(f"Error al buscar productos por categoría: {error}")
        return []
    finally:
        if conexion:
            conexion.close()


def actualizar_nombre(id_producto, nombre_nuevo):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE productos
            SET nombre = ?
            WHERE id = ?
        """, (nombre_nuevo, id_producto))

        conexion.commit()
    except Exception as error:
        print(f"Error al actualizar el producto: {error}")
    finally:
        if conexion:
            conexion.close()


def actualizar_descripcion(id_producto, descripcion_nuevo):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE productos
            SET descripcion = ?
            WHERE id = ?
        """, (descripcion_nuevo, id_producto))

        conexion.commit()
    except Exception as error:
        print(f"Error al actualizar el producto: {error}")
    finally:
        if conexion:
            conexion.close()


def actualizar_categoria(id_producto, categoria_nuevo):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE productos
            SET categoria = ?
            WHERE id = ?
        """, (categoria_nuevo, id_producto))

        conexion.commit()
    except Exception as error:
        print(f"Error al actualizar el producto: {error}")
    finally:
        if conexion:
            conexion.close()


def actualizar_cantidad(id_producto, cantidad_nuevo):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE productos
            SET cantidad = ?
            WHERE id = ?
        """, (cantidad_nuevo, id_producto))

        conexion.commit()
    except Exception as error:
        print(f"Error al actualizar el producto: {error}")
    finally:
        if conexion:
            conexion.close()


def actualizar_precio(id_producto, precio_nuevo):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE productos
            SET precio = ?
            WHERE id = ?
        """, (precio_nuevo, id_producto))

        conexion.commit()
    except Exception as error:
        print(f"Error al actualizar el producto: {error}")
    finally:
        if conexion:
            conexion.close()


def obtener_todos_los_productos():
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM productos ORDER BY id ASC")
        return cursor.fetchall()
    except Exception as error:
        print(f"Error al obtener los productos: {error}")
        return []
    finally:
        if conexion:
            conexion.close()


def eliminar_producto_por_id(id_producto):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        conexion.commit()
        return cursor.rowcount > 0
    except Exception as error:
        print(f"Error al eliminar el producto: {error}")
        return False
    finally:
        if conexion:
            conexion.close()


def obtener_productos_bajo_stock(limite):
    conexion = None
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE cantidad <= ?
            ORDER BY cantidad ASC, id ASC
        """, (limite,))
        return cursor.fetchall()
    except Exception as error:
        print(f"Error al generar el reporte de stock: {error}")
        return []
    finally:
        if conexion:
            conexion.close()