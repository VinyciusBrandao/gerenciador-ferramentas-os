from django.db import models


class OrdemServico(models.Model):
    numero = models.CharField(
        max_length=50,
        unique=True,
        help_text="Número da OS ou Obra"
    )

    descricao = models.CharField(max_length=255)
    cliente = models.CharField(max_length=150)
    local = models.CharField(max_length=150)

    data_inicio = models.DateField()
    data_fim = models.DateField(blank=True, null=True)

    STATUS_CHOICES = [
        ('aberta', 'Aberta'),
        ('em_execucao', 'Em Execução'),
        ('finalizada', 'Finalizada'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='aberta'
    )

    def __str__(self):
        return f"OS {self.numero} - {self.cliente}"
