# usuarios/urls.py
from django.urls import path
from . import views

app_name = "usuarios"

urlpatterns = [
    path("register/", views.registrar, name="register"),
    path("login/", views.fazer_login, name="login"),
    path("logout/", views.fazer_logout, name="logout"),
    path("perfil/", views.perfil, name="perfil"),
]
