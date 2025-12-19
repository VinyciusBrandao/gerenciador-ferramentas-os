from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_ferramentas, name='lista_ferramentas'),
]
