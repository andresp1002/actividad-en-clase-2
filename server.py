from flask import Flask, jsonify, request
import time

app = Flask(__name__)
# Los usuarios se almacenan en un diccionario llamado "users_db".
# Cada clave del diccionario es el ID del usuario (entero),
# y su valor es otro diccionario con las llaves "id", "name" y "email".
# Esto simula una pequeña base de datos en memoria.
users_db = {
    1: {"id": 1, "name": "Alice", "email": "alice@hotmail.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@yahoo.com"},
    3: {"id": 3, "name": "Charlie", "email": "charlie@gmail.com"}
}
# Endpoint GET -> /api/users/<int:user_id>
# Permite obtener la información de un usuario por su ID.
@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Endpoint síncrono para obtener información de un usuario"""
    print(f" Servidor: Recibida petición para usuario {user_id}")
    # Aquí se simula el procesamiento del servidor con una pausa de 2 segundos.
    # El programa "duerme" durante ese tiempo antes de responder.
    time.sleep(2)
    # Se busca el usuario en la estructura de datos (diccionario)
    user = users_db.get(user_id)
    if user:
        print(f" Servidor: Enviando respuesta para usuario {user_id}")
        return jsonify({"status": "success", "data": user})
     # Se devuelve un objeto JSON con el estado "success" y los datos del usuario.
    else:
        print(f" Servidor: Usuario {user_id} no encontrado")
        # Si el usuario no existe, se devuelve un JSON con "status": "error"
        # y un mensaje descriptivo, junto con el código HTTP 404.
        return jsonify({"status": "error", "message": "User not found"}), 404
# Endpoint POST -> /api/users
# Permite crear un nuevo usuario enviando su nombre y correo electrónico en formato JSON.
@app.route('/api/users', methods=['POST'])
def create_user():
    """Endpoint síncrono para crear un usuario"""
    print(" Servidor: Recibida petición para crear usuario")
  # Se obtiene el cuerpo de la solicitud (JSON) con name y email.   
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({"status": "error", "message": "Missing required fields"}), 400
     # Si faltan datos requeridos, se devuelve un mensaje de error y código 400.
    time.sleep(1)
    # Se crea un nuevo ID incrementando el valor máximo existente
    new_id = max(users_db.keys()) + 1
    new_user = {
        "id": new_id,
        "name": data['name'],
        "email": data['email']
    }
    users_db[new_id] = new_user
    # Se almacena el nuevo usuario en la "base de datos"

    print(f" Servidor: Usuario {new_id} creado exitosamente")
    return jsonify({"status": "success", "data": new_user}), 201
# Devuelve un JSON con el nuevo usuario creado y el estado "success"
# acompañado del código HTTP 201 (creado).
if __name__ == '__main__':
    print("🚀 Iniciando servidor síncrono en http://localhost:5000")
 # Se ejecuta el servidor Flask en modo debug
    app.run(debug=True, host='0.0.0.0', port=5000)
