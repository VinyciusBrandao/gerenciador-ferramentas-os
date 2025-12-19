from django.contrib.auth.decorators import user_passes_test

def grupo_requerido(grupos):
    def decorator(view_func):
        return user_passes_test(
            lambda u: u.is_authenticated and (
                u.is_superuser or u.groups.filter(name__in=grupos).exists()
            )
        )(view_func)
    return decorator
