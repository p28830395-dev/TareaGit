from datetime import datetime
import sqlite3
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DB_NAME = "tarea.db"
TABLA = "herramientas"


def get_db():
  return sqlite3.connect(DB_NAME)


def init_db():
  conn = get_db()
  cursor = conn.cursor()
  cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {TABLA}(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dominio TEXT NOT NULL,
            aplicacion TEXT NOT NULL,
            estado TEXT NOT NULL,
            ultima_modificacion TEXT NOT NULL
        );
    """)
  conn.commit()
  conn.close()


# Inicializamos la base de datos al arrancar
init_db()


@app.route("/api/herramientas", methods=["GET"])
def obtener_herramientas():
  conn = get_db()
  cursor = conn.cursor()
  cursor.execute(f"SELECT * FROM {TABLA}")
  rows = cursor.fetchall()
  conn.close()

  herramientas = [
      {
          "id": r[0],
          "dominio": r[1],
          "aplicacion": r[2],
          "estado": r[3],
          "ultima_modificacion": r[4],
      }
      for r in rows
  ]
  return jsonify(herramientas)


@app.route("/api/herramientas", methods=["POST"])
def crear_herramienta():
  data = request.json
  conn = get_db()
  cursor = conn.cursor()
  cursor.execute(
      f"INSERT INTO {TABLA} (dominio, aplicacion, estado, ultima_modificacion)"
      " VALUES (?, ?, ?, ?)",
      (
          data.get("dominio"),
          data.get("aplicacion"),
          data.get("estado"),
          str(datetime.now()),
      ),
  )
  conn.commit()
  conn.close()
  return jsonify({"message": "Herramienta creada con éxito"}), 201


@app.route("/api/herramientas/<int:id>", methods=["PUT"])
def actualizar_herramienta(id):
  data = request.json
  conn = get_db()
  cursor = conn.cursor()
  cursor.execute(
      f"UPDATE {TABLA} SET dominio = ?, aplicacion = ?, estado = ?, "
      "ultima_modificacion = ? WHERE id = ?",
      (
          data.get("dominio"),
          data.get("aplicacion"),
          data.get("estado"),
          str(datetime.now()),
          id,
      ),
  )
  conn.commit()
  conn.close()
  return jsonify({"message": "Herramienta actualizada con éxito"})


@app.route("/api/herramientas/<int:id>", methods=["DELETE"])
def eliminar_herramienta(id):
  conn = get_db()
  cursor = conn.cursor()
  cursor.execute(f"DELETE FROM {TABLA} WHERE id = ?", (id,))
  conn.commit()
  conn.close()
  return jsonify({"message": "Herramienta eliminada con éxito"})


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)
