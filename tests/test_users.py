# Importa la clase UsersApi que contiene las funciones para trabajar con la API
from pages.users_api_page import UsersApi

# Importa el logger para registrar mensajes durante las pruebas
from utils.logger import logger

# Importa pytest-check para realizar múltiples verificaciones,
# sin detener el test ante el primer error
import pytest_check as check


# Crea un objeto de la clase UsersApi
api = UsersApi()


# Test para obtener un usuario por ID
def test_get_one_user():

    # Guarda un mensaje en el archivo de log
    logger.info("Iniciando prueba GET usuario por ID")

    # Llama a la función get_one_user() para obtener el usuario con ID 1
    response = api.get_one_user(1)

    # Verifica que el código de estado HTTP sea 200
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    # Convierte la respuesta JSON en un diccionario de Python
    body = response.json()

    # Verifica que el ID recibido sea 1
    check.equal(
        body["id"],
        1,
        "EL ID NO COINCIDE"
    )

    # Comprueba que exista la clave "name"
    check.is_true(
        "name" in body,
        "NO EXISTE EL CAMPO name"
    )

    # Comprueba que exista la clave "email"
    check.is_true(
        "email" in body,
        "NO EXISTE EL CAMPO email"
    )

    # Guarda un mensaje indicando que la prueba terminó correctamente
    logger.info("Prueba GET usuario por ID finalizada correctamente")


# Test para obtener todos los usuarios
def test_get_users():

    # Guarda un mensaje en el log
    logger.info("Iniciando prueba GET todos los usuarios")

    # Ejecuta una petición GET /users
    response = api.get_users()

    # Comprueba que el servidor haya respondido con código 200
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    # Convierte la respuesta JSON en una lista de diccionarios
    users = response.json()

    # Verifica que la lista no esté vacía
    check.is_true(
        len(users) > 0,
        "NO SE ENCONTRARON USUARIOS"
    )

    # Verifica que el tipo de dato sea una lista
    check.is_true(
        isinstance(users, list),
        "LA RESPUESTA NO ES UNA LISTA"
    )

    # Guarda mensaje en el log
    logger.info("Prueba GET todos los usuarios finalizada correctamente")


# Test para crear un usuario
def test_create_user(users_data):

    # Guarda un mensaje en el log
    logger.info("Iniciando prueba POST usuario")

    # Llama a la función create_user() enviando los datos del fixture users_data
    response = api.create_user(
        users_data["name"],
        users_data["username"],
        users_data["email"]
    )

    # Verifica que la respuesta sea 201
    check.equal(
        response.status_code,
        201,
        "NO SE CREÓ EL USUARIO"
    )

    # Convierte el JSON de respuesta en un diccionario
    body = response.json()

    # Verifica que el nombre recibido sea el esperado
    check.equal(
        body["name"],
        users_data["name1"], #==>La clave "name1" no existe, se la definió para obtener un error al ejecutar el check.equal
        "EL NOMBRE NO COINCIDE"
    )

    # Verifica que el username recibido sea el esperado
    check.equal(
        body["username"],
        users_data["username"],
        "EL USERNAME NO COINCIDE"
    )

    # Verifica que el email recibido sea el esperado
    check.equal(
        body["email"],
        users_data["email"],
        "EL EMAIL NO COINCIDE"
    )

    # Guarda un mensaje indicando que la prueba terminó correctamente
    logger.info("Prueba POST usuario finalizada correctamente")