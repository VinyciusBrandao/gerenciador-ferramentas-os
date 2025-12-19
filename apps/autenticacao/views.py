from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.utils.timezone import now
from django.contrib import messages
from django.contrib.auth.decorators import login_required


from apps.inventario.models import Ferramenta
from apps.movimentacao.models import Movimentacao


def index_redirect(request):
    """Redireciona para home se autenticado, senão para login"""
    if request.user.is_authenticated:
        return redirect('home')
    return redirect('login')


@login_required
def home_view(request):
    total_ferramentas = Ferramenta.objects.count()

    ferramentas_em_uso = Ferramenta.objects.filter(status='uso').count()

    ferramentas_em_atraso = Movimentacao.objects.filter(
        data_devolucao_prevista__lt=now().date(),
        data_devolucao_real__isnull=True
    ).count()

    ultimas_movimentacoes = Movimentacao.objects.select_related(
        'ferramenta', 'colaborador'
    ).order_by('-data_saida')[:5]

    context = {
        'total_ferramentas': total_ferramentas,
        'ferramentas_em_uso': ferramentas_em_uso,
        'ferramentas_em_atraso': ferramentas_em_atraso,
        'ultimas_movimentacoes': ultimas_movimentacoes,
    }

    return render(request, 'home.html', context)


def login_view(request):
    # Se o usuário já estiver autenticado, redireciona para home
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Usuário ou senha inválidos')

    return render(request, 'autenticacao/login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')
