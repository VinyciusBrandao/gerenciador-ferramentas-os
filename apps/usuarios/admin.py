from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Colaborador


class ColaboradorResource(resources.ModelResource):
    class Meta:
        model = Colaborador


@admin.register(Colaborador)
class ColaboradorAdmin(ImportExportModelAdmin):
    resource_class = ColaboradorResource
    list_display = ('nome', 'matricula', 'user', 'departamento', 'ativo')
    search_fields = ('nome', 'matricula')
    list_filter = ('ativo', 'departamento')
    list_per_page = 20
    list_max_show_all = 100
    list_editable = ('departamento',)
    list_display_links = ('nome', 'matricula')
    list_select_related = ('user',)