import requests
from django.conf import settings 

def listar():
    respuesta = requests.get(f"{settings.API_URL}/tareas/")
    respuesta.raise_for_status()
    return respuesta.json()