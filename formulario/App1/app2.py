from flask import Flask, render_template, request, redirect
import mysql.connector
import os
import time

app = Flask(__name__)

# ✅ Función reutilizable para conectarse
def get_conexion():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user="root",
        password="root",
        database="replica"
    )

# ✅ Esperar a que MySQL esté listo antes de arrancar
def esperar_mysql(reintentos=10, espera=5):
    for i in range(reintentos):
        try:
            conn = get_conexion()
            conn.close()
            print("✅ MySQL listo")
            return
        except Exception as e:
            print(f"⏳ Esperando MySQL... intento {i+1}/{reintentos}")
            time.sleep(espera)
    raise Exception("❌ No se pudo conectar a MySQL")

@app.route("/")
def index():
    conexion = get_conexion()        
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM peliculas")
    peliculas = cursor.fetchall()
    cursor.close()
    conexion.close()                   

    nombre_nodo = os.getenv("NODO_NAME", "Servidor Desconocido")
    return render_template("index.html", peliculas=peliculas, nombre_nodo=nombre_nodo)

@app.route("/agregar", methods=["POST"])
def agregar():
    titulo = request.form["titulo"]
    genero = request.form["genero"]
    anio = request.form["anio"]
    director = request.form["director"]

    conexion = get_conexion()          
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO peliculas (titulo, genero, anio, director) VALUES (%s, %s, %s, %s)",
        (titulo, genero, anio, director)
    )
    conexion.commit()
    cursor.close()
    conexion.close()                   

    return redirect("/")

if __name__ == "__main__":
    esperar_mysql()                   
    app.run(host="0.0.0.0", port=5000, debug=True)