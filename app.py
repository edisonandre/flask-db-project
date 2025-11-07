from flask import Flask, request, jsonify, send_file
from psycopg2 import connect, extras

app = Flask(__name__)

# Parámetros de conexión a la base de datos
host = 'localhost'
port = 5432
dbname = 'AC_BD' # nombre correcto de la base de datos
username = 'postgres'
password = 123456

@app.route('/')
def inicio():
    return send_file('index.html')

def get_connection():
    conn = connect(host=host, port=port, dbname=dbname, user=username, password=password)
    return conn

@app.get('/datos') # Endpoint para obtener los datos
def get_users():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=extras.RealDictCursor)
    cur.execute('SELECT * FROM public.ac_py;')  # nombre correcto de la tabla
    users = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(users)

@app.post('/dato') # Endpoint para insertar un dato nuevo
def create_user():
    new_user = request.get_json()
    nombre = new_user['nombre']
    apellido = new_user['apellido']
    direccion = new_user['direccion']
    telefono = new_user['telefono']
    correo = new_user['correo']
    mensaje = new_user['mensaje']
    conn = get_connection()
    cur = conn.cursor(cursor_factory=extras.RealDictCursor)
    # Nota: corregido el nombre de la tabla y columna 'direccion'
    cur.execute(
        'INSERT INTO AC_PY (nombre, apellido, direccion, telefono, correo, mensaje) VALUES (%s, %s, %s, %s, %s, %s) RETURNING *',
        (nombre, apellido, direccion, telefono, correo, mensaje)
    )
    new_created_user = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return jsonify(new_created_user)

if __name__ == '__main__':
    app.run(debug=True)