# Importamos Flask y las funciones necesarias para manejar formularios y páginas.
from flask import Flask, flash, redirect, render_template, request, url_for
import mysql.connector

# Creamos la aplicación web.
app = Flask(__name__)

# Clave secreta para mensajes de sesión y flashes.
app.secret_key = "boreal-secret-key-2026"


# Ruta principal: abre la página de inicio.
@app.route("/")
def index():
    return render_template("index.html")


# Ruta de contacto: recibe el formulario y valida los datos.
@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    # Si el usuario envía el formulario, se procesan los datos.
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        correo = request.form.get("correo", "").strip()
        pais = request.form.get("pais", "").strip()
        telefono = request.form.get("telefono", "").strip()
        mensaje = request.form.get("mensaje", "").strip()

        # Validamos que los campos esenciales estén completos.
        if not nombre or not correo or not mensaje:
            flash("Completa nombre, correo y mensaje.")
            return redirect(url_for("contacto"))

        # Intentamos guardar el mensaje en la base de datos.
        try:
            conexion = mysql.connector.connect(
                host="localhost",
                user="root",
                password="mysql",
                database="boreal"
            )
            cursor = conexion.cursor()
            sql = "INSERT INTO mensajes (nombre, correo, pais, telefono, mensaje) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(sql, (nombre, correo, pais, telefono, mensaje))
            conexion.commit()
            cursor.close()
            conexion.close()
            flash("Tu mensaje fue enviado correctamente.")
        except mysql.connector.Error as err:
            flash(f"Error al guardar: {err}")
        
        return redirect(url_for("contacto"))

    # Si es GET, solo mostramos la página del formulario.
    return render_template("contacto.html")


# Este bloque se ejecuta solo si el archivo se corre directamente.
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
