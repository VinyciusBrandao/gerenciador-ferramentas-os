from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Categoria, Ferramenta


class FerramentaResource(resources.ModelResource):
    class Meta:
        model = Ferramenta


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    search_fields = ('nome',)


@admin.register(Ferramenta)
class FerramentaAdmin(ImportExportModelAdmin):
    resource_class = FerramentaResource
    list_display = ('nome', 'codigo_patrimonio', 'categoria', 'status')
    list_filter = ('status', 'categoria')
    search_fields = ('nome', 'codigo_patrimonio')
    list_per_page = 20
    list_max_show_all = 100
    list_editable = ('status',)
    list_display_links = ('nome', 'codigo_patrimonio')
    list_select_related = ('categoria',)