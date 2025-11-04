# core/forms.py
from django import forms
from .models import Jogo, Torneio, Equipe, Partida, Inscricao

class JogoForm(forms.ModelForm):
    class Meta:
        model = Jogo
        fields = ["nome", "genero", "plataforma", "imagem"]

class TorneioForm(forms.ModelForm):
    class Meta:
        model = Torneio
        fields = ["nome", "jogo", "data_inicio", "data_fim", "regras"]
        widgets = {
            "data_inicio": forms.DateInput(attrs={"type": "date"}),
            "data_fim": forms.DateInput(attrs={"type": "date"}),
        }


class EquipeForm(forms.ModelForm):
    class Meta:
        model = Equipe
        fields = ["nome", "jogo", "logo", "membros"]
        widgets = {"membros": forms.CheckboxSelectMultiple()}

class PartidaForm(forms.ModelForm):
    class Meta:
        model = Partida
        fields = ["torneio", "equipe_1", "equipe_2", "data_partida", "placar", "vencedor"]

class InscricaoForm(forms.ModelForm):
    class Meta:
        model = Inscricao
        fields = ["torneio", "equipe"]


class PartidaForm(forms.ModelForm):
    class Meta:
        model = Partida
        fields = ["torneio", "equipe_1", "equipe_2", "data_partida", "placar", "vencedor"]

    def clean(self):
        cleaned_data = super().clean()
        e1 = cleaned_data.get("equipe_1")
        e2 = cleaned_data.get("equipe_2")
        if e1 and e2 and e1 == e2:
            raise forms.ValidationError("As equipes não podem ser iguais.")
        return cleaned_data
