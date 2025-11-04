# core/models.py
from django.db import models
from django.conf import settings
from django.utils import timezone


class Jogo(models.Model):
    nome = models.CharField(max_length=150)
    genero = models.CharField(max_length=100, blank=True)
    plataforma = models.CharField(max_length=100, blank=True)
    imagem = models.ImageField(upload_to="jogos/", null=True, blank=True)

    def __str__(self):
        return self.nome


from django.utils import timezone

class Torneio(models.Model):
    nome = models.CharField(max_length=200)
    jogo = models.ForeignKey('Jogo', on_delete=models.CASCADE, related_name="torneios")
    data_inicio = models.DateField()
    data_fim = models.DateField()
    organizador = models.ForeignKey('usuarios.Usuario', on_delete=models.CASCADE, related_name="torneios")
    regras = models.TextField(blank=True)

    STATUS_CHOICES = (
        ('futuro', 'Futuro'),
        ('ativo', 'Ativo'),
        ('finalizado', 'Finalizado'),
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='futuro')

    def atualizar_status(self):
        """Define o status com base nas datas (sem salvar novamente)."""
        hoje = timezone.now().date()
        if self.data_fim < hoje:
            return 'finalizado'
        elif self.data_inicio > hoje:
            return 'futuro'
        else:
            return 'ativo'

    def save(self, *args, **kwargs):
        # Antes de salvar, ajusta o status conforme as datas
        self.status = self.atualizar_status()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nome} ({self.jogo.nome})"


class Equipe(models.Model):
    nome = models.CharField(max_length=150)
    logo = models.ImageField(upload_to="equipes/", null=True, blank=True)
    jogo = models.ForeignKey(Jogo, on_delete=models.CASCADE, related_name="equipes")
    membros = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="equipes", blank=True)

    def __str__(self):
        return self.nome

class Partida(models.Model):
    torneio = models.ForeignKey(Torneio, on_delete=models.CASCADE, related_name="partidas")
    equipe_1 = models.ForeignKey(Equipe, on_delete=models.CASCADE, related_name="partidas_as_equipe1")
    equipe_2 = models.ForeignKey(Equipe, on_delete=models.CASCADE, related_name="partidas_as_equipe2")
    vencedor = models.ForeignKey(Equipe, on_delete=models.SET_NULL, related_name="vitorias", null=True, blank=True)
    data_partida = models.DateTimeField()
    placar = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.equipe_1} x {self.equipe_2} - {self.torneio.nome}"

class Inscricao(models.Model):
    torneio = models.ForeignKey(Torneio, on_delete=models.CASCADE, related_name="inscricoes")
    equipe = models.ForeignKey(Equipe, on_delete=models.CASCADE, related_name="inscricoes")
    data_inscricao = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("torneio", "equipe")

    def __str__(self):
        return f"{self.equipe.nome} em {self.torneio.nome}"
