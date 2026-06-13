from flask import Flask, render_template, request, redirect
import mysql.connector
import os 

app = Flask(__name__)

# Configuración de la conexión utilizando las variables de entorno de Docker
conexion = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user="root",
    password="root",
    database="replica"
)

@app.route("/")
def index():
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM peliculas")
    peliculas = cursor.fetchall()
    cursor.close() # Buena práctica: cerrar el cursor
    
    # Capturamos el nombre del nodo para pasarlo a la vista
    nombre_nodo = os.getenv("NODO_NAME", "Servidor Desconocido")
    
    # CORREGIDO: Se añade 'nombre_nodo=nombre_nodo' para que el HTML pueda renderizarlo
    return render_template("index.html", peliculas=peliculas, nombre_nodo=nombre_nodo)

@app.route("/agregar", methods=["POST"])
def agregar():
    titulo = request.form["titulo"]
    genero = request.form["genero"]
    anio = request.form["anio"]
    director = request.form["director"]

    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO peliculas (titulo, genero, anio, director) VALUES (%s, %s, %s, %s)",
        (titulo, genero, anio, director)
    )
    conexion.commit() # Guarda los cambios y los propaga a través de la replicación maestro-maestro
    cursor.close()

    return redirect("/") 

if __name__ == "__main__":
    # CORREGIDO: Cambiado a puerto 5000 para que coincida exactamente con tu Docker-Compose
    app.run(host="0.0.0.0", port=5000, debug=True)