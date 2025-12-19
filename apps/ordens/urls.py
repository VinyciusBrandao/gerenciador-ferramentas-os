from django.urls import path
from .views import lista_os, relatorio_os

urlpatterns = [
    path('', lista_os, name='lista_os'),
    path('<str:numero>/relatorio/', relatorio_os, name='relatorio_os'),
]
