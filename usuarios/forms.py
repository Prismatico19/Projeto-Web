# usuarios/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Usuario

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    tipo = forms.ChoiceField(choices=Usuario.TIPOS)

    class Meta:
        model = Usuario
        fields = ["username", "email", "tipo", "avatar", "password1", "password2"]

class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Usuário")
    password = forms.CharField(widget=forms.PasswordInput, label="Senha")
