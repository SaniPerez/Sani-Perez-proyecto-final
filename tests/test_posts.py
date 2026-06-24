# Importa la clase PostsApi que contiene las funciones para acceder a la API
from pages.posts_api_page import PostsApi

# Importa el logger para registrar mensajes durante las pruebas
from utils.logger import logger

# Importa pytest-check para realizar múltiples verificaciones,
# sin detener la ejecución ante el primer error
import pytest_check as check


# Crea un objeto de la clase PostsApi
api = PostsApi()


# Test para obtener un post por ID
def test_get_one_post():

    # Guarda un mensaje en el archivo de log
    logger.info("Iniciando prueba GET post por ID")

    # Ejecuta GET /posts/1
    response = api.get_one_post(1)

    # Verifica que el código HTTP sea 200
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    # Convierte la respuesta JSON en un diccionario de Python
    body = response.json()

    # Comprueba que el ID recibido sea 1
    check.equal(
        body["id"],
        1,
        "EL ID NO COINCIDE"
    )

    # Comprueba que exista la clave "title"
    check.is_true(
        "title" in body,
        "NO EXISTE EL CAMPO title"
    )

    # Comprueba que exista la clave "body"
    check.is_true(
        "body" in body,
        "NO EXISTE EL CAMPO body"
    )

    # Guarda un mensaje indicando que la prueba finalizó correctamente
    logger.info("Prueba GET post por ID finalizada correctamente")


# Test para obtener todos los posts
def test_get_posts():

    # Guarda un mensaje en el archivo de log
    logger.info("Iniciando prueba GET todos los posts")

    # Ejecuta GET /posts
    response = api.get_posts()

    # Comprueba que el servidor responda con código 200
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    # Convierte la respuesta JSON en una lista de diccionarios
    posts = response.json()

    # Verifica que la lista tenga elementos
    check.is_true(
        len(posts) > 0,
        "NO SE ENCONTRARON POSTS"
    )

    # Verifica que la respuesta sea una lista
    check.is_true(
        isinstance(posts, list),
        "LA RESPUESTA NO ES UNA LISTA"
    )

    # Guarda un mensaje indicando que la prueba terminó correctamente
    logger.info("Prueba GET todos los posts finalizada correctamente")


# Test para crear un nuevo post
def test_create_post(posts_data):

    # Guarda un mensaje en el archivo de log
    logger.info("Iniciando prueba POST")

    # Llama a la función create_posts() enviando los datos del fixture posts_data
    response = api.create_posts(
        posts_data["title"],
        posts_data["body"],
        posts_data["userId"]
    )

    # Verifica que el código de respuesta sea 201
    check.equal(
        response.status_code,
        210, #==>El código de respuesta "210" no es válido, se lo definió para obtener un error al ejecutar el check.equal
        "NO SE CREÓ EL POST"
    )

    # Convierte la respuesta JSON en un diccionario
    body = response.json()

    # Comprueba que el título recibido sea el mismo enviado
    check.equal(
        body["title"],
        posts_data["title"],
        "EL TITULO NO COINCIDE"
    )

    # Comprueba que el cuerpo del post coincida
    check.equal(
        body["body"],
        posts_data["body"],
        "EL CONTENIDO NO COINCIDE"
    )

    # Comprueba que el userId recibido sea el esperado
    check.equal(
        body["userId"],
        posts_data["userId"],
        "EL USER ID NO COINCIDE"
    )

    # Guarda un mensaje indicando que la prueba finalizó correctamente
    logger.info("Prueba POST finalizada correctamente")