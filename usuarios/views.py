# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import RegistroForm, LoginForm
from django.contrib import messages

def registrar(request):
    if request.method == "POST":
        form = RegistroForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:home")
    else:
        form = RegistroForm()
    return render(request, "usuarios/register.html", {"form": form})

def fazer_login(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("core:home")
    else:
        form = LoginForm()
    return render(request, "usuarios/login.html", {"form": form})

def fazer_logout(request):
    logout(request)
    return redirect("usuarios:login")

@login_required
def perfil(request):
    return render(request, "usuarios/perfil.html")
