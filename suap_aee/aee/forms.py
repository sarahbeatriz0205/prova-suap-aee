from django import forms
from datetime import date
from .models import Estudante

class EstudanteForm(forms.ModelForm):
    class Meta:
        model = Estudante
        fields = ["matricula", "nome", "data_nascimento", "curso", "necessidade"]
        widgets = {
            "matricula": forms.TextInput(attrs={"class": "form-control"}),
            "nome": forms.TextInput(attrs={"class": "form-control"}),
            "curso": forms.TextInput(attrs={"class": "form-control"}),
            "data_nascimento": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date",}),
            "necessidade": forms.Select(attrs={"class": "form-select"}),
        }

    def clean_data_nascimento(self):
        data_nascimento = self.cleaned_data.get("data_nascimento")
        hoje = date.today()

        if data_nascimento >= hoje:
            raise forms.ValidationError("A data de nascimento não pode ser no futuro.")
        return data_nascimento