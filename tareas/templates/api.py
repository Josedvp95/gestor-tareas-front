import requets

from django.conf import settings

TIMEOUT = 5 

def listar():
    respuesta = requests.get(f"{settings.API_URL}/tareas", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()

def crear_tarea(titulo: str):
    tarea = {"titulos": titulo, "Hecha":False }
    respuesta = resquests.post(f"{settings.API_URL}/tareas", json= tarea, timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()
