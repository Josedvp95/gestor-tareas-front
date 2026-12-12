from django.urls import path
from . import views
 
urlpatterns = [
    path("tareas/", views.listar, name="listar"),
    path("", views.listar, name="listar"),
    path("tareas/nuevas", views.crear, name="crear"),
    path("tareas/<int:tarea_id>/completar", views.completar, name="completar"),
    path("tareas/<int:tarea_id>/eliminar", views.eliminar, name="eliminar"),
]
    