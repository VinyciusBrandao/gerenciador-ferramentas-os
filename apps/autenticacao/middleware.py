from django.shortcuts import redirect
from django.urls import resolve
from django.conf import settings


class RequireLoginMiddleware:
    """
    Middleware que exige autenticação para todas as páginas,
    exceto login, logout, admin e arquivos estáticos/media.
    """
    
    # URLs que não precisam de autenticação
    EXEMPT_URLS = [
        'login',
        'logout',
        'index',
    ]
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Permite acesso a arquivos estáticos e media sem autenticação
        if request.path.startswith(settings.STATIC_URL) or request.path.startswith(settings.MEDIA_URL):
            return self.get_response(request)
        
        # Permite acesso ao admin sem autenticação (o Django já gerencia isso)
        if request.path.startswith('/admin/'):
            return self.get_response(request)
        
        # Verifica se o usuário está acessando uma URL que precisa de autenticação
        if not request.user.is_authenticated:
            # Resolve o nome da URL atual
            try:
                resolver_match = resolve(request.path_info)
                url_name = resolver_match.url_name
                
                # Se não for uma URL isenta, redireciona para login
                if url_name not in self.EXEMPT_URLS:
                    return redirect('login')
            except Exception:
                # Se não conseguir resolver a URL (404, etc), permite passar
                # O Django retornará 404 normalmente
                pass
        
        response = self.get_response(request)
        return response

