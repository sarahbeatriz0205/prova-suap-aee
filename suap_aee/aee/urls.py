from django.urls import path
from .views import EstudanteView

app_name = "aee"

urlpatterns = [
    path("", EstudanteView.listar, name="listar_estudantes"),
    path("cadastrar_estudante/", EstudanteView.form_cadastrar, name="form_cadastrar_estudante"),
    path("cadastrar_estudante/salvar/", EstudanteView.cadastrar_estudante, name="cadastrar_estudante"),
    path("editar_estudante/<int:estudante_id>/", EstudanteView.form_editar, name="form_editar_estudante"),
    path("editar_estudante/<int:estudante_id>/salvar", EstudanteView.editar_estudante, name="editar_estudante"),
]