from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_movimentacoes, name='lista_movimentacoes'),
    path('abertas/', views.movimentacoes_abertas, name='movimentacoes_abertas'),
    path('checkout/', views.checkout_ferramenta, name='checkout'),
    path('checkin/<int:movimentacao_id>/', views.checkin_ferramenta, name='checkin'),
]
