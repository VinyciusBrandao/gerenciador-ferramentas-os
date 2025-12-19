from django.db import models
from django.utils import timezone

from apps.usuarios.models import Colaborador
from apps.inventario.models import Ferramenta
from apps.ordens.models import OrdemServico
from django.core.exceptions import ValidationError



class Movimentacao(models.Model):
    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.PROTECT,
        related_name='movimentacoes'
    )

    colaborador = models.ForeignKey(Colaborador, on_delete=models.PROTECT)
    ferramenta = models.ForeignKey(Ferramenta, on_delete=models.PROTECT)

    data_saida = models.DateTimeField(default=timezone.now)
    data_devolucao_prevista = models.DateField()
    data_devolucao_real = models.DateTimeField(blank=True, null=True)

    assinatura_saida = models.TextField(help_text="Assinatura em Base64")

    foto_entrega = models.ImageField(
        upload_to='movimentacoes/entrega/',
        blank=True,
        null=True
    )

    foto_devolucao = models.ImageField(
        upload_to='movimentacoes/devolucao/',
        blank=True,
        null=True
    )

    observacoes_devolucao = models.TextField(blank=True)

    def clean(self):
        if not self.data_devolucao_real:
            existe_aberta = Movimentacao.objects.filter(
                ferramenta=self.ferramenta,
                data_devolucao_real__isnull=True
            ).exclude(id=self.id).exists()

            if existe_aberta:
                raise ValidationError(
                    'Esta ferramenta já possui uma movimentação em aberto.'
                )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)   


    def __str__(self):
        return f"{self.ferramenta} → OS {self.ordem_servico.numero}"
