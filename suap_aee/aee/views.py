from django.shortcuts import render, redirect
from .forms import EstudanteForm
from .services import EstudanteService

class EstudanteView:
    @staticmethod
    def listar(request):
        estudantes = EstudanteService.listar_estudantes()
        contexto = {"estudantes": estudantes}
        return render(request, "painel.html", contexto)
    
    @staticmethod
    def form_cadastrar(request):
        form = EstudanteForm()
        contexto = {"form" : form}
        return render(request, "cadastrar_estudante.html", contexto)
    
    @staticmethod
    def cadastrar_estudante(request):
        form = EstudanteForm(request.POST)
        if form.is_valid():
            f = form.save(commit=False)
            EstudanteService.cadastrar_estudante(f.matricula, f.nome, f.data_nascimento, f.curso, f.necessidade)
            return redirect("aee:listar_estudantes")
        return render(request, "cadastrar_estudante.html", {"form": form})
    
    @staticmethod
    def form_editar(request, estudante_id):
        estudante = EstudanteService.buscar_por_id(estudante_id)
        form = EstudanteForm(instance=estudante)
        contexto = {"form": form, "estudante": estudante}
        return render(request, "editar_estudante.html", contexto)
    
    @staticmethod
    def editar_estudante(request, estudante_id):
        estudante = EstudanteService.buscar_por_id(estudante_id)
        form = EstudanteForm(request.POST, instance=estudante)
        if form.is_valid():
            f = form.save(commit=False)
            EstudanteService.editar_estudante(estudante_id, f.matricula, f.nome, f.data_nascimento, f.curso, f.necessidade)
            return redirect("aee:listar_estudantes")
        return render(request, "editar_estudante.html", {"form": form, "estudante": estudante})