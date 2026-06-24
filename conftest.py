#El archivo conftest.py, es un archivo especial, que no hace falta importar para utilizar.
#Estructuras estáticas(Features, datos, etc)

import pytest

#En confest.py Ponemos la estructura básica de un comentario.
@pytest.fixture
def posts_data():
    return{
        "title": "Mi primer publicación",
        "body": "Detalle de mi primer posteo",
        "userId": 1
    }


@pytest.fixture
def users_data():
    return{
        "name": "Sani Dalila",
        "username" : "Sani",
        "email" : "sanidalila@gmail.com"
    }

def pytest_html_report_title(report):
    report.title = "API JSONPLAYHOLDER - POST"






