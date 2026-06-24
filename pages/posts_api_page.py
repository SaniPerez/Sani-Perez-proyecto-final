# Importa la librería requests para realizar peticiones HTTP
import requests

# Importa el logger definido en utils/logger.py
from utils.logger import logger


# Clase encargada de trabajar con el endpoint /posts
class PostsApi:

    # URL base de la API JSONPlaceholder
    URL_BASE = "https://jsonplaceholder.typicode.com"


    # Función para obtener todos los posts
    def get_posts(self):

        # Escribe un mensaje informativo en el archivo de log
        logger.info("Obteniendo todos los posts")

        # Realiza una petición GET al endpoint /posts
        return requests.get(
            f"{self.URL_BASE}/posts"
        )


    # Función para obtener un post por ID
    def get_one_post(self, post_id):

        # Guarda en el log qué ID se está buscando
        logger.info(f"Obteniendo post con ID {post_id}")

        # Realiza una petición GET al endpoint /posts/{id}
        return requests.get(
            f"{self.URL_BASE}/posts/{post_id}"
        )


    # Función para crear un nuevo post
    def create_posts(self, title, body, user_id):

        # Escribe un mensaje en el log
        logger.info("Creando nuevo post")

        # Diccionario que contiene los datos del nuevo post
        data = {
            # Título del post
            "title": title,

            # Contenido del post
            "body": body,

            # ID del usuario asociado al post
            "userId": user_id
        }

        # Envía una petición POST al endpoint /posts
        # El parámetro json convierte automáticamente el diccionario a JSON
        return requests.post(
            f"{self.URL_BASE}/posts",
            json=data
        )