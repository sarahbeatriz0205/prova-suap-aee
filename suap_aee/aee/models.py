from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from .enum import StatusEnum

class Usuario(AbstractUser):
    matricula = models.CharField(max_length=14)

class Necessidade(models.Model):
    nome = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.nome}"

class Estudante(models.Model):
    matricula = models.CharField(max_length=14, unique=True)
    nome = models.CharField(max_length=255)
    data_nascimento = models.DateField()
    curso = models.CharField(max_length=255)
    necessidade = models.ForeignKey(Necessidade, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.matricula } - {self.nome}"

class PEI(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE, related_name="peis")
    periodo = models.CharField(max_length=6)
    objetivos = models.TextField()
    adaptacoes = models.TextField()
    situacao = models.CharField(max_length=10, choices=StatusEnum.choices)

class HistoricoPEI(models.Model):
    pei = models.ForeignKey(PEI, on_delete=models.CASCADE, related_name="historico_pei")
    situacao_anterior = models.CharField(max_length=10, choices=StatusEnum.choices)
    situacao_nova = models.CharField(max_length=10, choices=StatusEnum.choices)
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT, related_name="historico_pei_usuario")
    data_hora = models.DateTimeField()
    justificativa = models.TextField()

class Acompanhamento(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE, related_name="acompanhamentos")
    data = models.DateField()
    autor = models.CharField(max_length=255)
    orientacao_pedagogica = models.CharField(max_length=255)
    observacao_sigilosa = models.TextField()