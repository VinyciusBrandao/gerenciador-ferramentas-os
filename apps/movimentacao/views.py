from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils.timezone import now
from django.db.models import OuterRef, Exists

from apps.autenticacao.decorators import grupo_requerido


from apps.inventario.models import Ferramenta
from apps.usuarios.models import Colaborador
from apps.ordens.models import OrdemServico
from .models import Movimentacao



@grupo_requerido(['Almoxarifado'])
def checkout_ferramenta(request):

    if request.method == 'POST':
        ferramenta_id = request.POST.get('ferramenta')
        colaborador_id = request.POST.get('colaborador')
        os_id = request.POST.get('ordem_servico')
        data_prevista = request.POST.get('data_devolucao_prevista')
        assinatura = request.POST.get('assinatura_saida')
        foto_entrega = request.FILES.get('foto_entrega')

        ferramenta = get_object_or_404(Ferramenta, id=ferramenta_id)
        colaborador = get_object_or_404(Colaborador, id=colaborador_id)
        os = get_object_or_404(OrdemServico, id=os_id)

        # 🔒 REGRA DE NEGÓCIO CRÍTICA
        # Não permitir mais de uma movimentação aberta por ferramenta
        em_uso = Movimentacao.objects.filter(
            ferramenta=ferramenta,
            data_devolucao_real__isnull=True
        ).exists()

        if em_uso:
            messages.error(
                request,
                'Esta ferramenta já está em uso e não pode ser emprestada novamente.'
            )
            return redirect('checkout')

        Movimentacao.objects.create(
            ferramenta=ferramenta,
            colaborador=colaborador,
            ordem_servico=os,
            data_saida=now(),
            data_devolucao_prevista=data_prevista,
            assinatura_saida=assinatura,
            foto_entrega=foto_entrega
        )

        # Status é consequência, não regra
        ferramenta.status = 'uso'
        ferramenta.save()

        messages.success(request, 'Check-out realizado com sucesso.')
        return redirect('home')

    # 🔎 FERRAMENTAS DISPONÍVEIS = NÃO TÊM MOVIMENTAÇÃO ABERTA
    mov_aberta = Movimentacao.objects.filter(
        ferramenta=OuterRef('pk'),
        data_devolucao_real__isnull=True
    )

    ferramentas_disponiveis = Ferramenta.objects.annotate(
        em_uso=Exists(mov_aberta)
    ).filter(em_uso=False)

    context = {
        'ferramentas': ferramentas_disponiveis,
        'colaboradores': Colaborador.objects.filter(ativo=True),
        'ordens': OrdemServico.objects.filter(
            status__in=['aberta', 'em_execucao']
        ),
    }

    return render(request, 'movimentacao/checkout.html', context)


@login_required
def lista_movimentacoes(request):
    """Lista todas as movimentações (abertas e fechadas)"""
    movimentacoes = Movimentacao.objects.all().select_related(
        'ferramenta',
        'colaborador',
        'ordem_servico'
    ).order_by('-data_saida')

    return render(
        request,
        'movimentacao/lista.html',
        {'movimentacoes': movimentacoes}
    )


@login_required
def movimentacoes_abertas(request):
    movimentacoes = Movimentacao.objects.filter(
        data_devolucao_real__isnull=True
    ).select_related(
        'ferramenta',
        'colaborador',
        'ordem_servico'
    )

    return render(
        request,
        'movimentacao/abertas.html',
        {'movimentacoes': movimentacoes}
    )


@login_required
def checkin_ferramenta(request, movimentacao_id):
    movimentacao = get_object_or_404(
        Movimentacao,
        id=movimentacao_id,
        data_devolucao_real__isnull=True
    )

    if request.method == 'POST':
        observacoes = request.POST.get('observacoes_devolucao')
        foto_devolucao = request.FILES.get('foto_devolucao')

        movimentacao.data_devolucao_real = now()
        movimentacao.observacoes_devolucao = observacoes
        movimentacao.foto_devolucao = foto_devolucao
        movimentacao.save()

        ferramenta = movimentacao.ferramenta
        ferramenta.status = 'disponivel'
        ferramenta.save()

        messages.success(request, 'Ferramenta devolvida com sucesso.')
        return redirect('movimentacoes_abertas')

    return render(
        request,
        'movimentacao/checkin.html',
        {'movimentacao': movimentacao}
    )
