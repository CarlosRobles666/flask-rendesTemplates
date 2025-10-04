#pip install mysql-connector-python
import mysql.connector

#Esta función devuelve una conexión lista 
# para usar a una base de datos MySQL, utilizando los datos de acceso que tú le das (usuario, contraseña, base de datos, etc.).
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="ddffwcrfrf",#modif
        password="dewcdrefecec",#modif
        database="dcedcece"#modif
    )
  #Esta función se encarga de insertar un nuevo cliente (usuario) en la base de datos MySQL, y devuelve el ID del nuevo registro creado.
def crear_customer(nombre,apellido, email, telefono):
    conn = get_connection()
    cursor = conn.cursor()
    sql = """INSERT INTO usuarios 
             (nombre,apellido, email, telefono) 
             VALUES (%s, %s, %s, %s)"""
    values = (nombre,apellido, email, telefono)
    cursor.execute(sql, values)
    conn.commit()
    last_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return last_id
# esta funcion muestra los datos de la tabla usuarios
def obtener_usuarios():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from usuarios")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows
# Esta función busca y devuelve un solo usuario desde la base de datos, utilizando su ID como criterio.
def obtener_usuario(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from usuarios where idusuario=%s", (id,))
    rows = cursor.fetchone()
    cursor.close()
    conn.close()
    return rows
# Actualiza el correo y el teléfono de un usuario en la base de datos MySQL, usando su idusuario como referencia.
def actualizar_usuario(idusuario, email, telefono):
    conn = get_connection()
    cursor = conn.cursor()
    values = (email,telefono, idusuario)
    cursor.execute("update usuarios set email=%s, telefono=%s where idusuario=%s", values)
    conn.commit()
    cursor.close()
    conn.close()
    return "usuario actualizado"
#Esta función se conecta a una base de datos, elimina un usuario
#específico de la tabla usuarios (basado en su idusuario), guarda los cambios y cierra la conexión, devolviendo un mensaje de éxito.
def eliminar_usuario(idusuario):
    conn = get_connection()
    cursor = conn.cursor()
    values = (idusuario,)
    cursor.execute("delete from usuarios where idusuario=%s", values)
    conn.commit()
    cursor.close()
    conn.close()

    return "usuario eliminado"
