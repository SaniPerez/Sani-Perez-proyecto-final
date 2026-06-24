## PROYECTO FINAL - Automatización utilizando API JSONPlaceholder.

====================================================================================================
# Autor: Sani Dalila Pérez Palacio.
# Instructor:  Brayann Farfan
# Tutora: Amancay Arribillaga
# Comisión: 26142
====================================================================================================

## Descripción.

# Este proyecto es un Framework de pruebas automatizadas desarrollado en Python, utilizando Pytest
  y Requests para validar los endpoints de la API pública JSONPlaceholder.

----------------------------------------------------------------------------------------------------

## Tecnologías utilizadas.

- Python 
- Requests
- Pytest
- Pytest-check
- Pytest-html
- Logging

----------------------------------------------------------------------------------------------------

## Estructura del proyecto


PROYECTO-FINAL
│
├── pages/
│       posts_api_page.py
│       users_api_page.py
│
├── tests/
│       test_posts.py
│       test_users.py
│
├── utils/
│       logger.py
│
├── logs/
│       execution.log
│
├── reports/
│       report.html
│
├── conftest.py
├── pytest.ini
└── requirements.txt
└── README.md

----------------------------------------------------------------------------------------------------

## Instalación de dependencias.

Para verificar que versión de Python esta instalado, ejecutar en la terminal:
python --versión

Para verificar la versión de pip:
pip --versión

Para instalar cada librería:

-Requests (sirve para hacer llamadas HTTP a APIs (GET, POST, PUT, DELETE)).

Instalación: pip install requests

Para verificar: pip show requests

-Pytest (Framework sirve para ejecutar pruebas automáticas).

Instalación: pip install pytest

Para verificar: pytest --version

-Pytest-check (permite hacer validaciones sin que el test se detenga en el primer error).

Instalación: pip install pytest-check

Para verificar: pip show pytest-check

-Pytest-html (genera reportes HTML de las pruebas).

Instalación: pip install pytest-html

Para verificar: pip show pytest-html

-Reportes:
pytest --html=report.html (esto crea: report.html, con el resultado de los tests).

-Logging (No se instala con pip). Logging ya viene incluido dentro de Python, es una librería estándar.

ó

Guardar todos los comandos anteriores en el archivo requirements.txt y luego ejecutarlo con:

pip install -r requirements.txt


-Creación del archivo requirements.txt:

pip freeze > requirements.txt

(este comando sirve para crear o actualizar el archivo requirements.txt, con la lista de librerías instaladas en nuestro 
entorno Python y sus versiones también).

----------------------------------------------------------------------------------------------------

## Ejecución de pruebas.
Para ejecutar varios comandos, con sólo ejecutar el comando pytest:
-Crear un archivo pytest.ini en la raíz del proyecto.
-En el interior del archivo poner los comandos a ejecutar con pytest
[pytest]
addopts =
    -v
    --self-contained-html
    --html=reports/report.html
    -s #permite visualizar los prints

  Comando para ejecutar todos los tests:
  pytest -v
  
----------------------------------------------------------------------------------------------------

## Creación de Reporte HTML.

El reporte se genera automáticamente en: reports/report.html

----------------------------------------------------------------------------------------------------

## Logs.

Los registros de ejecución se almacenan en: logs/execution.log

----------------------------------------------------------------------------------------------------

## API utilizada

https://jsonplaceholder.typicode.com

----------------------------------------------------------------------------------------------------

## Casos de prueba implementados.

-GET /posts             ->(Obtiene todos los posts).

-GET /posts/{id}        ->(Obtiene un post por ID). 

-POST /posts            ->(Crea un nuevo post).

-GET /users             ->(Obtiene todos los users).

-GET /users/{id}        ->(Obtiene un user por ID). 

-POST /users            ->(Crea un nuevo user).

----------------------------------------------------------------------------------------------------

## Patrón utilizado

Page Object Model (POM)

----------------------------------------------------------------------------------------------------
## Github:

nombre del repositorio: Sani-Perez-proyecto-final



