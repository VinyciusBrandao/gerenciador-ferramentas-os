from django.contrib import admin
from .models import OrdemServico


@admin.register(OrdemServico)
class OrdemServicoAdmin(admin.ModelAdmin):
    list_display = ('numero', 'cliente', 'status', 'data_inicio', 'data_fim')
    search_fields = ('numero', 'cliente')
    list_filter = ('status',)
