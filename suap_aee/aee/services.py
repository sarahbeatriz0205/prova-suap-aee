from .models import Estudante, Necessidade
from datetime import date
from django.core.exceptions import ObjectDoesNotExist

class EstudanteService:
    @staticmethod
    def cadastrar_estudante(matricula: str, nome: str, data_nascimento: str, curso: str, necessidade: str):
        hoje = date.today()
        if data_nascimento >= hoje:
            raise Exception("A data de nascimento não pode ser no futuro.")
        estudante = Estudante(matricula=matricula, nome=nome, data_nascimento=data_nascimento, curso=curso, necessidade=necessidade)
        estudante.save()
        return estudante

    @staticmethod
    def listar_estudantes():
        return Estudante.objects.all()

    @staticmethod
    def editar_estudante(estudante_id: int, matricula: str, nome: str, data_nascimento: str, curso: str, necessidade: str):
        estudante = Estudante.objects.filter(id=estudante_id).first()
        if not estudante:
            raise ObjectDoesNotExist("Estudante inexistente")
        estudante.matricula = matricula
        estudante.nome = nome
        estudante.data_nascimento = data_nascimento
        estudante.curso = curso
        estudante.necessidade = necessidade
        estudante.save()
        return estudante
    
    @staticmethod
    def buscar_por_id(estudante_id: int):
        estudante = Estudante.objects.filter(id=estudante_id).first()
        if not estudante:
            raise ObjectDoesNotExist("Estudante inexistente")
        return estudante

class NecessidadeService:
    @staticmethod
    def cadastrar_necessidade(nome: str):
        necessidade = Necessidade(nome=nome)
        return necessidade