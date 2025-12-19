from django.contrib.auth.models import User
from django.db import models


class Colaborador(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Usuário do sistema (opcional)"
    )

    nome = models.CharField(max_length=150)
    matricula = models.CharField(max_length=50, unique=True)
    departamento = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20, blank=True, null=True)

    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nome} ({self.matricula})"
