# core/urls.py
from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("jogos/", views.jogos_list, name="jogos_list"),
    path("jogos/novo/", views.jogo_create, name="jogo_create"),
    path("jogos/<int:pk>/editar/", views.jogo_update, name="jogo_update"),
    path("jogos/<int:pk>/deletar/", views.jogo_delete, name="jogo_delete"),

    path("torneios/", views.torneios_list, name="torneios_list"),
    path("torneios/novo/", views.torneio_create, name="torneio_create"),
    path("torneios/<int:pk>/editar/", views.torneio_update, name="torneio_update"),
    path("torneios/<int:pk>/deletar/", views.torneio_delete, name="torneio_delete"),

    path("equipes/", views.equipes_list, name="equipes_list"),
    path("equipes/novo/", views.equipe_create, name="equipe_create"),
    path("equipes/<int:pk>/editar/", views.equipe_update, name="equipe_update"),
    path("equipes/<int:pk>/deletar/", views.equipe_delete, name="equipe_delete"),

    path("partidas/", views.partidas_list, name="partidas_list"),
    path("partidas/novo/", views.partida_create, name="partida_create"),
    path("partidas/<int:pk>/editar/", views.partida_update, name="partida_update"),
    path("partidas/<int:pk>/deletar/", views.partida_delete, name="partida_delete"),

    path("inscricoes/", views.inscricoes_list, name="inscricoes_list"),
    path("inscricoes/novo/", views.inscricao_create, name="inscricao_create"),

    path("api/equipes/<int:torneio_id>/", views.equipes_por_torneio, name="equipes_por_torneio"),


]
