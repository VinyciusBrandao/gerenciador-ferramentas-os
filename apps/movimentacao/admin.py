from django.contrib import admin
from .models import Movimentacao


@admin.register(Movimentacao)
class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ('ferramenta', 'colaborador', 'data_saida', 'data_devolucao_prevista')
    list_filter = ('data_saida',)
    '''NOVO PARA EXPORTAR Vinycius'''
    search_fields = ('ferramenta__nome', 'colaborador__user__username')
    list_per_page = 20
    list_max_show_all = 100
    list_editable = ('data_devolucao_prevista',)
    list_display_links = ('ferramenta', 'colaborador')
    list_select_related = ('ferramenta', 'colaborador')
    list_filter = ('data_saida',)
    list_per_page = 20
    list_max_show_all = 100
    list_editable = ('data_devolucao_prevista',)
    list_display_links = ('ferramenta', 'colaborador')
    list_select_related = ('ferramenta', 'colaborador')
    list_filter = ('data_saida',)