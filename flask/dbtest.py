#pip install mysql-connector-python
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="tienda"
    )
  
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

def obtener_usuarios():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from usuarios")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def obtener_usuario(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select * from usuarios where idusuario=%s", (id,))
    rows = cursor.fetchone()
    cursor.close()
    conn.close()
    return rows

def actualizar_usuario(idusuario, email, telefono):
    conn = get_connection()
    cursor = conn.cursor()
    values = (email,telefono, idusuario)
    cursor.execute("update usuarios set email=%s, telefono=%s where idusuario=%s", values)
    conn.commit()
    cursor.close()
    conn.close
    return "usuario actualizado"

def eliminar_usuario(idusuario):
    conn = get_connection()
    cursor = conn.cursor()
    values = (idusuario,)
    cursor.execute("delete from usuarios where idusuario=%s", values)
    conn.commit()
    cursor.close()
    conn.close
    return "usuario eliminado"