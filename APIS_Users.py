import requests

base_url = "https://jsonplaceholder.typicode.com"

#Endpoint GET: Consultar usuarios

response_get = requests.get(f"{base_url}/users")
print("GET Users")
print("Codigo de estado:", response_get.status_code)
print("Respuesta JSON:", response_get.json())

#Endpoint POST: Crear un nuevo usuario

new_user = {
    "name": "Julian Mogollon",
    "username": "julian11",
    "email": "julian11@gmail.com"
}

response_post = requests.post(f"{base_url}/users", json=new_user)
print("\nPOST Create User")
print("Codigo de estado:", response_post.status_code)
print("Respuesta JSON:", response_post.json())

#Endpoint PUT: Actualizar un usuario existente

user_update = {
    "name": "Carlos Perez",
    "username": "carlosperez",
    "email": "carlos@gmail.com" 
}

response_put = requests.put(f"{base_url}/users/1", json=user_update)
print("\nPUT Update User")
print("Codigo de estado:", response_put.status_code)
print("Respuesta JSON:", response_put.json())

#Endpoint DELETE: Eliminar un usuario

response_delete = requests.delete(f"{base_url}/users/1")
print("\nDELETE User")
print("Codigo de estado:", response_delete.status_code)
print("Respuesta JSON:", response_delete.json())