import requests

from django.conf import settings

TIMEOUT = 5 

def listar():
    respuesta = requests.get(f"{settings.API_URL}/tareas", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()

def crear_tarea(titulo: str):
    tarea = {"titulo": titulo, "realizada":False }
    respuesta = requests.post(f"{settings.API_URL}/tareas", json= tarea, timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()

def completar(tarea_id):
    tarea = _obtener_tarea(tarea_id)
    body = { "titulo": tarea["titulo"], "realizada": True}
    respuesta = requests.put(f"{settings.API_URL}/tareas/{tarea_id}", json=body, timeout=TIMEOUT)
    respuesta.raise_for_status()

def _obtener_tarea(tarea_id):
    respuesta = requests.get(f"{settings.API_URL}/tareas/{tarea_id}", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()

def eliminar(tarea_id):
    respuesta = requests.delete(f"{settings.API_URL}/tareas/{tarea_id}", timeout=TIMEOUT)
    respuesta.raise_for_status()