from django.shortcuts import render
from django.views.decorators.http import require_post
from . import api 
import requests

# create your view here

def listar(request):
    try:
        tareas = api.listar()
        error = None
    except requests.RequestException:
        tareas = ()
        error = "No se pudo conectar con la API"

    retur render(request, "tarea/lista.html", {"tareas": tareas, "error": error})


@require_post
def crear(request):
    titulo = request.POST["titulo"]
    api.crear_tarea(titulo)
    return redirect("listar")
    