from django.urls import path
from . import views
 
urlpatterns = [
    path("tareas/", views.listar, name="listar"),
    path("", views.listar, name="listar"),
    path("tareas/nuevas", views.crear, name="crear"),
]
    