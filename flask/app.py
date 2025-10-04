from flask import Flask, request
from flask import render_template
from flask import url_for, redirect, flash

app = Flask(__name__)
app.secret_key = "clave_secreta"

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

# Ruta principal que muestra la plantilla index.html con el título "sobre nosotros"
@app.route("/")
def hello():
    return render_template("index.html", titulo="sobre nosotros")
# Procesa el formulario de registro, crea un nuevo usuario y muestra mensajes de éxito o error
@app.route("/registro", methods=["POST"])
def registro():
    if request.method == "POST":
        nombre = request.form["nombre"]
        apellido = request.form["apellido"]
        email = request.form["email"]
        telefono = request.form["telefono"]
        respuesta = crear_customer(nombre, apellido, email, telefono)
        flash("se registro el usuario de forma exitosa")
        return redirect(url_for("registrarse"))
    flash("se presento un error")
    return redirect(url_for("registrarse"))
# Ruta para mostrar la página de registro
# Cuando un usuario accede a "/registrarse", se carga y muestra la plantilla HTML "registrarse.html"    
@app.route("/registrarse")
def registrarse():
    return render_template("registrarse.html")

@app.route("/usuarios")
def usuarios():
    usuarios = obtener_usuarios()
    return render_template("usuarios.html", usuarios=usuarios)

@app.route("/usuario/<int:id>")
def usuario(id):
    usuario = obtener_usuario(id)
    return render_template("usuario.html", usuario=usuario)

@app.route("/eliminar/<int:id>")
def eliminar(id):
    respuesta = eliminar_usuario(id)
    flash(respuesta)
    return redirect(url_for("usuarios"))

@app.route("/editar/<int:id>", methods=["POST","GET"])
def editar(id):
    if request.method == "POST":
        email = request.form["email"]
        telefono = request.form["telefono"]
        respuesta = actualizar_usuario(id, email, telefono)
        flash(respuesta)
        return redirect(url_for("usuarios"))
    usuario = obtener_usuario(id)
    return render_template("editar.html", usuario=usuario)

 if __name__ == "__main__":

    app.run(debug=True) 
