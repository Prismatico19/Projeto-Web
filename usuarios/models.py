# usuarios/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    TIPOS = (
        ("organizador", "Organizador"),
        ("jogador", "Jogador"),
    )
    tipo = models.CharField(max_length=20, choices=TIPOS, default="jogador")
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)

    def __str__(self):
        return self.username
