from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import OuterRef, Exists

from .models import Ferramenta
from apps.movimentacao.models import Movimentacao

@login_required
def lista_ferramentas(request):

    mov_aberta = Movimentacao.objects.filter(
        ferramenta=OuterRef('pk'),
        data_devolucao_real__isnull=True
    )

    ferramentas = Ferramenta.objects.annotate(
        em_uso=Exists(mov_aberta)
    ).order_by('nome')

    return render(
        request,
        'inventario/lista_ferramentas.html',
        {'ferramentas': ferramentas}
    )
