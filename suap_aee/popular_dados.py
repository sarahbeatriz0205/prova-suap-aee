from datetime import date
from django.core.management.base import BaseCommand
from django.utils import timezone
from aee.models import (
    Usuario,
    Necessidade,
    Estudante,
    PEI,
    HistoricoPEI,
    Acompanhamento,
)
from aee.enum import StatusEnum

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "suap_aee.settings")
django.setup()

class Command(BaseCommand):
    help = "Popula o banco de dados com registros iniciais para o sistema AEE."

    def handle(self, *args, **options):
        self.stdout.write("Iniciando população de dados...")

        prof1, criado = Usuario.objects.get_or_create(
            username="prof_ana",
            defaults={
                "matricula": "20201014040001",
                "first_name": "Ana",
                "last_name": "Souza",
                "email": "ana.souza@ifrn.edu.br",
                "is_staff": True,
            },
        )
        if criado:
            prof1.set_password("senha123")
            prof1.save()

        prof2, criado = Usuario.objects.get_or_create(
            username="prof_carlos",
            defaults={
                "matricula": "20191014040002",
                "first_name": "Carlos",
                "last_name": "Lima",
                "email": "carlos.lima@ifrn.edu.br",
                "is_staff": True,
            },
        )
        if criado:
            prof2.set_password("senha123")
            prof2.save()

        nec_tea, _ = Necessidade.objects.get_or_create(
            nome="Transtorno do Espectro Autista (TEA)"
        )
        nec_tdah, _ = Necessidade.objects.get_or_create(
            nome="Transtorno do Déficit de Atenção com Hiperatividade (TDAH)"
        )
        nec_baixa_visao, _ = Necessidade.objects.get_or_create(
            nome="Baixa Visão"
        )

        est1, _ = Estudante.objects.get_or_create(
            matricula="20251014040010",
            defaults={
                "nome": "Mariana Oliveira",
                "data_nascimento": date(2008, 4, 12),
                "curso": "Técnico Integrado em Informática",
                "necessidade": nec_tea,
            },
        )

        est2, _ = Estudante.objects.get_or_create(
            matricula="20251014040011",
            defaults={
                "nome": "Lucas Mendes",
                "data_nascimento": date(2007, 9, 23),
                "curso": "Técnico Integrado em Mecatrônica",
                "necessidade": nec_tdah,
            },
        )

        est3, _ = Estudante.objects.get_or_create(
            matricula="20251014040012",
            defaults={
                "nome": "Beatriz Santos",
                "data_nascimento": date(2008, 11, 5),
                "curso": "Técnico Integrado em Administração",
                "necessidade": nec_baixa_visao,
            },
        )

        status_valores = [choice[0] for choice in StatusEnum.choices]
        status_inicial = status_valores[0]
        status_seguinte = status_valores[1] if len(status_valores) > 1 else status_valores[0]

        pei1, _ = PEI.objects.get_or_create(
            estudante=est1,
            periodo="2026.1",
            defaults={
                "objetivos": "Desenvolver autonomia na organização das atividades avaliativas e comunicação em grupo.",
                "adaptacoes": "Tempo estendido em provas, enunciados objetivos e sala com menor estímulo sonoro.",
                "situacao": status_seguinte,
            },
        )

        pei2, _ = PEI.objects.get_or_create(
            estudante=est2,
            periodo="2026.1",
            defaults={
                "objetivos": "Melhorar o foco durante aulas expositivas e entregas de projetos práticos.",
                "adaptacoes": "Divisão de tarefas longas em etapas menores e assento nas primeiras fileiras.",
                "situacao": status_inicial,
            },
        )

        HistoricoPEI.objects.get_or_create(
            pei=pei1,
            situacao_anterior=status_inicial,
            situacao_nova=status_seguinte,
            usuario=prof1,
            defaults={
                "data_hora": timezone.now(),
                "justificativa": "PEI revisado e aprovado pela equipe pedagógica e docente.",
            },
        )

        Acompanhamento.objects.get_or_create(
            estudante=est1,
            data=date(2026, 3, 10),
            autor="Ana Souza (Docente AEE)",
            defaults={
                "orientacao_pedagogica": "Disponibilizar roteiro prévio das aulas práticas de laboratório.",
                "observacao_sigilosa": "Estudante apresentou boa adaptação à turma, mas relatou ansiedade em seminários.",
            },
        )

        Acompanhamento.objects.get_or_create(
            estudante=est3,
            data=date(2026, 3, 15),
            autor="Carlos Lima (Docente AEE)",
            defaults={
                "orientacao_pedagogica": "Utilizar fonte ampliada (mínimo 18pt) e alto contraste nos materiais impressos.",
                "observacao_sigilosa": "Família informou acompanhamento oftalmológico regular.",
            },
        )

        self.stdout.write(self.style.SUCCESS("Banco populado com sucesso!"))
