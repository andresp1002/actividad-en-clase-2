import requests
import time

def get_user_sync(user_id):
    """Función síncrona para obtener un usuario"""
    print(f"Cliente: Solicitando usuario {user_id}...")
    start_time = time.time()
    
    try:
        response = requests.get(f'http://localhost:5000/api/users/{user_id}')
        end_time = time.time()
        
        if response.status_code == 200:
            user_data = response.json()
            print(f"Cliente: Recibido usuario {user_id} - {user_data['data']['name']} "
                  f"(Tiempo: {end_time - start_time:.2f}s)")
            return user_data
        else:
            print(f"Cliente: Error obteniendo usuario {user_id} - {response.json()}")
            return None
            
    except requests.exceptions.ConnectionError:
        print(f"Cliente: No se pudo conectar al servidor para usuario {user_id}")
        return None

def create_user_sync(name, email):
    """Función síncrona para crear un usuario"""
    print(f"Cliente: Creando usuario {name}...")
    start_time = time.time()
    
    user_data = {"name": name, "email": email}
    response = requests.post('http://localhost:5000/api/users', json=user_data)
    end_time = time.time()
    
    if response.status_code == 201:
        result = response.json()
        print(f"Cliente: Usuario creado - {result['data']['name']} "
              f"(Tiempo: {end_time - start_time:.2f}s)")
        return result
    else:
        print(f"Cliente: Error creando usuario - {response.json()}")
        return None

def demo_secuencial():
    """Demostración del comportamiento síncrono secuencial"""
    print("\n" + "="*50)
    print("DEMOSTRACIÓN SÍNCRONA SECUENCIAL")
    print("="*50)
    
    start_total = time.time()
    
    user1 = get_user_sync(1)
    user2 = get_user_sync(2)
    user3 = get_user_sync(3)
    
    end_total = time.time()
    print(f"\n Tiempo total secuencial: {end_total - start_total:.2f} segundos")

if __name__ == '__main__':
    demo_secuencial()
    time.sleep(3)
    print("\n" + "="*50)
    print("CREACIÓN DE USUARIO")
    print("="*50)

    new_user = create_user_sync("Andres", "andres@gmail.com")

    if new_user:
        new_user_id = new_user['data']['id']
        user_info = get_user_sync(new_user_id)
        
        if user_info:
            print(f"Usuario obtenido correctamente: {user_info['data']}")
