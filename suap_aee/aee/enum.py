from django.db import models

class StatusEnum(models.TextChoices):
    RASCUNHO = ("RASCUNHO", "Rascunho")
    EM_ANALISE = ("EM_ANALISE", "Em análise")
    APROVADO = ("APROVADO", "Aprovado")
    DEVOLVIDO = ("DEVOLVIDO", "Devolvido")