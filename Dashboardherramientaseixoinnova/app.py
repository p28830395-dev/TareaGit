import sqlite3
from datetime import datetime
from flask import Flask, request

def crear_conexion(nombredb):
  if nombredb != "" :
    return sqlite3.connect(nombredb) #, check_same_thread=False

ntabla= "herramientas"

def creartabala(conexion:sqlite3.Connection,nombre_tabla):
  consulta = f"""
  CREATE TABLE IF NOT EXISTS {nombre_tabla}(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dominio TEXT NOT NULL,
    aplicacion TEXT NOT NULL,
    estado TEXT NOT NULL,
    ultima_modificacion TEXT NOT NULL
  );
  """
  cursor:sqlite3.Cursor = conexion.cursor()
  cursor.execute(consulta)
  conexion.commit()


def insertar_herramienta(conexion:sqlite3.Connection, nombre_tabla:str, dominio:str, aplicacion:str, estado:str, ultima_modificacion:str):
  consulta = f" INSERT INTO {nombre_tabla} (dominio, aplicacion, estado, ultima_modificacion) VALUES (?, ?, ?, ?)"
  cursor = conexion.cursor()
  cursor.execute(consulta, (dominio, aplicacion, estado, ultima_modificacion))
  conexion.commit()



def recuperar_herramienta( conexion:sqlite3.Connection , nombre_tabla):
  consulta = f"SELECT * FROM {nombre_tabla} "
  cursor = conexion.cursor()
  cursor.execute(consulta)
  conexion.commit()
  return cursor.fetchall()

def actualizar_herramienta(conexion:sqlite3.Connection, nombre_tabla, id, dominio, aplicacion, estado, ultima_modificacion):
  consulta = f"UPDATE {nombre_tabla} SET  dominio = ? , aplicacion = ? , estado = ? , ultima_modificacion = ? WHERE id = ?"
  cursor = conexion.cursor()
  cursor.execute(consulta, ( dominio, aplicacion, estado, ultima_modificacion, id))

def eliminar_herramienta(conexion:sqlite3.Connection, nombre_tabla, id):
  consulta = f"DELETE FROM {nombre_tabla} WHERE id = ? "
  cursor = conexion.cursor()
  cursor.execute(consulta, (int(id),))
  conexion.commit()

dominio_c=""
aplicacion_c=""
estado_c=""

app = Flask(__name__)

@app.route('/', methods=["GET", "POST"])
def inicio():
    c= crear_conexion(nombredb="tarea.db")
    creartabala(conexion=c, nombre_tabla=ntabla)
    
    if request.method == "POST":
      herramientas : tuple =recuperar_herramienta(conexion=c, nombre_tabla=ntabla)
      dominio_c:str = request.form.get("dominio")
      aplicacion_c:str = request.form.get("aplicacion")
      estado_c:str = request.form.get("estado")
      insertar_herramienta(conexion=c, nombre_tabla=ntabla, dominio=dominio_c, aplicacion=aplicacion_c, estado=estado_c, ultima_modificacion=str(datetime.now()) ) 
    
    herramientas : tuple =recuperar_herramienta(conexion=c, nombre_tabla=ntabla)
    filas_html=""
    for h in herramientas:
        filas_html += f"<tr><td>{h[0]}</td><td>{h[1]}</td><td>{h[2]}</td><td>{h[3]}</td><td>{h[4]}</td><td><a href='/editar/{h[0]}'>Editar</a></td><td><a href='/borrar/{h[0]}'>Borrar</a></td></tr>"
    c.close
    return f'''
    
    <h1>Herramientas Eixoinnova</h1>
    <table border="1" cellpadding="5">
        <tr>
            <th>ID</th><th>Dominio</th><th>Aplicación</th><th>Estado</th><th>Última Modificación</th><th>Acciones</th>
        </tr>
        {filas_html}
    </table>
    
    <form method="POST" action="/">
        <h3>Cubre los datos y pulsa el boton para añadir una herramienta<h3>
        <table border="1" cellpadding="5">
        <tr>
          <th>Dominio</th><th>Aplicación</th><th>Estado</th>
        </tr>


        <tr>
          <th><input type="text" name="dominio" required>
          </th>
          <th><input type="text" name="aplicacion" required>
          </th>
          <th><input type="text" name="estado" required>
          </th>  
        </tr>
        </table>

        <button size="50px" type="submit">Insertar</button>

    </form>
    
    '''

@app.route("/editar/<int:id_herramienta>", methods=["GET", "POST"])
def editar(id_herramienta):
    c = crear_conexion(nombredb="tarea.db")
    creartabala(conexion=c, nombre_tabla=ntabla)
    
    if request.method == "POST":
        dominio = request.form.get("dominio")
        aplicacion = request.form.get("aplicacion")
        estado = request.form.get("estado")
        
        actualizar_herramienta(conexion=c, 
            nombre_tabla=ntabla, 
            id=id_herramienta, 
            dominio=dominio, 
            aplicacion=aplicacion, 
            estado=estado, 
            ultima_modificacion=str(datetime.now())
        )    
    c.close()
    return f"""
        <h1>Editar Herramienta (ID: {id_herramienta})</h1>
        <form method="POST">
            <p>Dominio</p>
            <input type="text" name="dominio" required>
                
            <p>Aplicacion</p>
            <input type="text" name="aplicacion" required>
                
            <p>Estado</p>
            <input type="text" name="estado" required>
                
            <br><br>
            <button type="submit">Guardar cambios</button>
        </form>
        
        <p><a href="/">Volver atrás</a></p>
    """

@app.route("/borrar/<int:id_herramienta>", methods=["GET", "POST"])
def borrar(id_herramienta):
    c = crear_conexion(nombredb="tarea.db")
    creartabala(conexion=c, nombre_tabla=ntabla)
    
    if request.method == "POST":
      eliminar_herramienta(conexion=c, nombre_tabla=ntabla, id=id_herramienta)    
    c.close()
    return f"""
        <h1>Borrar Herramienta (ID: {id_herramienta})</h1>
        <form method="POST">
            <p>Estas seguro de querer borrar esta herramienta?</p>
            <button type="submit">Borrar herramien</button>
        </form>
        
        <p><a href="/">Volver atrás</a></p>
    """



@app.errorhandler(404)
def pagina_no_encontrada(error):
    return '''
    <h1>Error 404</h1>
    <p><a href="/">Volver al inicio</a></p>
    
    
    ''',404



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
