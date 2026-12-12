from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from . import api 
import requests


# create your view here

MESSAGE_ERROR = "Ups estamos presentando un problema, intenta más tarde"

def listar(request):
    try:
        tareas = api.listar()
        error = None
    except requests.RequestException:
        tareas = ()
        error = "No se pudo conectar con la API"

    return render(request, "tarea/lista.html", {"tareas": tareas, "error": error})


@require_POST
def crear(request):
    titulo = request.POST["titulo"]
    api.crear_tarea(titulo)
    return redirect("listar")


@require_POST
def completar(request, tarea_id):
    api.completar(tarea_id)
    return redirect("listar")

@require_POST
def eliminar(request, tarea_id):
    try:
        api.eliminar(tarea_id)
    except requests.RequestException:
        messages.error(request, MESSAGE_ERROR)
    return redirect("listar")  
    
