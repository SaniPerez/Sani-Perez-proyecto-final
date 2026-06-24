import logging #permite crear registros (logs) de lo que hace el programa.
import os #permite interactuar con el sistema operativo, por ejemplo crear carpetas.

#El logger sirve para tener el historial de todo lo que hace el framework.

#Crear una carpeta llamada logs (si no existe).
os.makedirs("logs",exist_ok=True) #FileExistsError

logging.basicConfig(
    filename="logs/execution.log",
    #Define el nivel mínimo de mensajes que se van a guardar.
    level=logging.INFO,
    #Define el formato del mensaje.
    format='%(asctime)s %(levelname)s %(name)s - %(message)s',
    force=True
)

#Crea un objeto logger. 
#__name__ toma automáticamente el nombre del archivo actual.
logger = logging.getLogger(__name__)