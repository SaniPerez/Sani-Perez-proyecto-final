# Importa la librería requests para realizar peticiones HTTP.
import requests

# Importa el logger definido en utils/logger.py
from utils.logger import logger


# Clase encargada de trabajar con el endpoint /users
class UsersApi:

    # URL base de la API JSONPlaceholder
    URL_BASE = "https://jsonplaceholder.typicode.com"


    # Función para obtener todos los usuarios
    def get_users(self):

        # Guarda un mensaje en el archivo de logs
        logger.info("Obteniendo todos los usuarios")

        # Realiza una petición GET al endpoint /users
        return requests.get(
            f"{self.URL_BASE}/users"
        )


    # Función para obtener un usuario por su ID
    def get_one_user(self, user_id):

        # Guarda un mensaje indicando qué usuario se busca
        logger.info(f"Obteniendo usuario con ID {user_id}")

        # Realiza una petición GET al endpoint /users/{id}
        return requests.get(
            f"{self.URL_BASE}/users/{user_id}"
        )


    # Función para crear un nuevo usuario
    def create_user(self, name, username, email):

        # Guarda un mensaje en el log
        logger.info("Creando nuevo usuario")

        # Diccionario que contiene los datos del usuario
        data = {
            "name": name,
            "username": username,
            "email": email
        }

        # Envía una petición POST con el diccionario en formato JSON
        return requests.post(
            f"{self.URL_BASE}/users",
            json=data
        )