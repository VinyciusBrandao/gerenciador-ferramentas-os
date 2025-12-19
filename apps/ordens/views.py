from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from django.utils.timezone import now
from datetime import timedelta
from apps.autenticacao.decorators import grupo_requerido



from .models import OrdemServico
from apps.movimentacao.models import Movimentacao

@grupo_requerido(['Gestor'])
def lista_os(request):
    ordens = OrdemServico.objects.all().order_by('-data_inicio')

    return render(
        request,
        'ordens/lista_os.html',
        {'ordens': ordens}
    )



@grupo_requerido(['Gestor'])
def relatorio_os(request, numero):
    os = get_object_or_404(OrdemServico, numero=numero)


    movimentacoes = Movimentacao.objects.filter(
        ordem_servico=os
    ).select_related(
        'ferramenta',
        'colaborador'
    )

    total_custo = 0
    itens = []

    for mov in movimentacoes:
        fim = mov.data_devolucao_real or now()
        duracao = fim - mov.data_saida

        dias = max(duracao.days, 1)  # mínimo 1 dia
        custo = dias * mov.ferramenta.custo_diario

        total_custo += custo

        itens.append({
            'ferramenta': mov.ferramenta,
            'colaborador': mov.colaborador,
            'inicio': mov.data_saida,
            'fim': mov.data_devolucao_real,
            'dias': dias,
            'tipo': mov.ferramenta.tipo,
            'custo_diario': mov.ferramenta.custo_diario,
            'custo_total': custo,
            'em_uso': mov.data_devolucao_real is None
        })

    context = {
        'os': os,
        'itens': itens,
        'total_custo': total_custo
    }

    return render(request, 'ordens/relatorio_os.html', context)
