from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['nome']


class Ferramenta(models.Model):
    STATUS_CHOICES = [
        ('disponivel', 'Disponível'),
        ('uso', 'Em Uso'),
        ('manutencao', 'Manutenção'),
        ('baixa', 'Baixa'),
    ]

    TIPO_CHOICES = [
        ('propria', 'Própria'),
        ('alugada', 'Alugada'),
    ]

    nome = models.CharField(max_length=150)
    codigo_patrimonio = models.CharField(max_length=50, unique=True)

    categoria = models.ForeignKey('Categoria', on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='disponivel')

    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES,
        default='propria'
    )

    custo_diario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text="Custo diário da ferramenta (aluguel ou custo interno)"
    )

    foto_principal = models.ImageField(upload_to='ferramentas/', blank=True, null=True)

    def __str__(self):
        return f"{self.nome} ({self.codigo_patrimonio})"
