# core/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Jogo, Torneio, Equipe, Partida, Inscricao
from .forms import JogoForm, TorneioForm, EquipeForm, PartidaForm, InscricaoForm
from django.db.models import Count

# from django.shortcuts import render


from django.http import JsonResponse


def home(request):
    torneios_qs = Torneio.objects.order_by("-data_inicio")
    paginator = Paginator(torneios_qs, 6)
    page = request.GET.get("page")
    torneios = paginator.get_page(page)
    return render(request, "core/home.html", {"torneios": torneios})

# <&><$><&><$><&><$><&><$><&><$> Jogo <&><$><&><$><&><$><&><$><&><$>
def jogos_list(request):
    jogos_qs = Jogo.objects.all().order_by("nome")
    paginator = Paginator(jogos_qs, 10)
    jogos = paginator.get_page(request.GET.get("page"))
    return render(request, "core/jogos_list.html", {"jogos": jogos})

@login_required
def jogo_create(request):
    if request.method == "POST":
        form = JogoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Jogo criado.")
            return redirect("core:jogos_list")
    else:
        form = JogoForm()
    return render(request, "core/jogo_form.html", {"form": form})

@login_required
def jogo_update(request, pk):
    jog = get_object_or_404(Jogo, pk=pk)
    if request.method == "POST":
        form = JogoForm(request.POST, request.FILES, instance=jog)
        if form.is_valid():
            form.save()
            messages.success(request, "Jogo atualizado.")
            return redirect("core:jogos_list")
    else:
        form = JogoForm(instance=jog)
    return render(request, "core/jogo_form.html", {"form": form})

@login_required
def jogo_delete(request, pk):
    jog = get_object_or_404(Jogo, pk=pk)
    if request.method == "POST":
        jog.delete()
        messages.success(request, "Jogo removido.")
        return redirect("core:jogos_list")
    return render(request, "core/confirm_delete.html", {"object": jog})

# <&><$><&><$><&><$><&><$><&><$> Torneio <&><$><&><$><&><$><&><$><&><$>

def torneios_list(request):
    status_filtro = request.GET.get("status", "todos")


    torneios_qs = Torneio.objects.select_related("jogo", "organizador").prefetch_related("inscricoes__equipe")

    if status_filtro != "todos":
        torneios_qs = torneios_qs.filter(status=status_filtro)

    paginator = Paginator(torneios_qs.order_by("-data_inicio"), 6)
    torneios = paginator.get_page(request.GET.get("page"))

    contagens = (
        Torneio.objects.values("status")
        .annotate(qtd=Count("id"))
    )

    total_futuro = total_ativo = total_finalizado = 0

    for c in contagens:
        if c["status"] == "futuro":
            total_futuro = c["qtd"]
        elif c["status"] == "ativo":
            total_ativo = c["qtd"]
        elif c["status"] == "finalizado":
            total_finalizado = c["qtd"]

    total_todos = Torneio.objects.count()

    from .models import Equipe
    equipes = Equipe.objects.all().order_by("nome")

    contexto = {
        "torneios": torneios,
        "equipes": equipes,
        "status_filtro": status_filtro,
        "total_futuro": total_futuro,
        "total_ativo": total_ativo,
        "total_finalizado": total_finalizado,
        "total_todos": total_todos,
    }
    return render(request, "core/torneios_list.html", contexto)



@login_required
def torneio_create(request):
    if request.user.tipo != "organizador":
        messages.error(request, "Apenas organizadores podem criar torneios.")
        return redirect("core:torneios_list")
    if request.method == "POST":
        form = TorneioForm(request.POST)
        if form.is_valid():
            torneio = form.save(commit=False)
            torneio.organizador = request.user
            torneio.save()
            messages.success(request, "Torneio criado.")
            return redirect("core:torneios_list")
    else:
        form = TorneioForm()
    return render(request, "core/torneio_form.html", {"form": form})

@login_required
def torneio_update(request, pk):
    torneio = get_object_or_404(Torneio, pk=pk)
    if request.user != torneio.organizador:
        messages.error(request, "Somente o organizador pode editar esse torneio.")
        return redirect("core:torneios_list")
    if request.method == "POST":
        form = TorneioForm(request.POST, instance=torneio)
        if form.is_valid():
            form.save()
            messages.success(request, "Torneio atualizado.")
            return redirect("core:torneios_list")
    else:
        form = TorneioForm(instance=torneio)
    return render(request, "core/torneio_form.html", {"form": form})

@login_required
def torneio_delete(request, pk):
    torneio = get_object_or_404(Torneio, pk=pk)
    if request.user != torneio.organizador:
        messages.error(request, "Somente o organizador pode deletar esse torneio.")
        return redirect("core:torneios_list")
    if request.method == "POST":
        torneio.delete()
        messages.success(request, "Torneio removido.")
        return redirect("core:torneios_list")
    return render(request, "core/confirm_delete.html", {"object": torneio})

# <&><$><&><$><&><$><&><$><&><$> Equipe <&><$><&><$><&><$><&><$><&><$>
def equipes_list(request):
    equipes_qs = Equipe.objects.select_related("jogo").all().order_by("nome")
    paginator = Paginator(equipes_qs, 10)
    equipes = paginator.get_page(request.GET.get("page"))
    return render(request, "core/equipes_list.html", {"equipes": equipes})

@login_required
def equipe_create(request):
    if request.method == "POST":
        form = EquipeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Equipe criada.")
            return redirect("core:equipes_list")
    else:
        form = EquipeForm()
    return render(request, "core/equipe_form.html", {"form": form})

@login_required
def equipe_update(request, pk):
    equipe = get_object_or_404(Equipe, pk=pk)
    if request.method == "POST":
        form = EquipeForm(request.POST, request.FILES, instance=equipe)
        if form.is_valid():
            form.save()
            messages.success(request, "Equipe atualizada.")
            return redirect("core:equipes_list")
    else:
        form = EquipeForm(instance=equipe)
    return render(request, "core/equipe_form.html", {"form": form})

@login_required
def equipe_delete(request, pk):
    equipe = get_object_or_404(Equipe, pk=pk)
    if request.method == "POST":
        equipe.delete()
        messages.success(request, "Equipe removida.")
        return redirect("core:equipes_list")
    return render(request, "core/confirm_delete.html", {"object": equipe})

# <&><$><&><$><&><$><&><$><&><$> Partida <&><$><&><$><&><$><&><$><&><$>
def partidas_list(request):
    partidas_qs = Partida.objects.select_related("torneio", "equipe_1", "equipe_2").order_by("-data_partida")
    paginator = Paginator(partidas_qs, 10)
    partidas = paginator.get_page(request.GET.get("page"))
    return render(request, "core/partidas_list.html", {"partidas": partidas})

@login_required
def partida_create(request):
    if request.method == "POST":
        form = PartidaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Partida criada.")
            return redirect("core:partidas_list")
    else:
        form = PartidaForm()
    return render(request, "core/partida_form.html", {"form": form})

@login_required
def partida_update(request, pk):
    partida = get_object_or_404(Partida, pk=pk)
    if request.method == "POST":
        form = PartidaForm(request.POST, instance=partida)
        if form.is_valid():
            form.save()
            messages.success(request, "Partida atualizada.")
            return redirect("core:partidas_list")
    else:
        form = PartidaForm(instance=partida)
    return render(request, "core/partida_form.html", {"form": form})

@login_required
def partida_delete(request, pk):
    partida = get_object_or_404(Partida, pk=pk)
    if request.method == "POST":
        partida.delete()
        messages.success(request, "Partida removida.")
        return redirect("core:partidas_list")
    return render(request, "core/confirm_delete.html", {"object": partida})


@login_required
def inscricoes_list(request):
    inscricoes_qs = Inscricao.objects.select_related("torneio", "equipe").order_by("-data_inscricao")
    paginator = Paginator(inscricoes_qs, 10)
    inscricoes = paginator.get_page(request.GET.get("page"))
    return render(request, "core/inscricoes_list.html", {"inscricoes": inscricoes})

@login_required
def inscricao_create(request):
    if request.method == "POST":
        form = InscricaoForm(request.POST)
        if form.is_valid():

            torneio = form.cleaned_data["torneio"]
            equipe = form.cleaned_data["equipe"]
            if Inscricao.objects.filter(torneio=torneio, equipe=equipe).exists():
                messages.error(request, "Esta equipe já está inscrita nesse torneio.")
            else:
                form.save()
                messages.success(request, "Equipe inscrita com sucesso!")
                return redirect("core:inscricoes_list")
    else:
        form = InscricaoForm()
    return render(request, "core/inscricao_form.html", {"form": form})


@login_required
def equipes_por_torneio(request, torneio_id):
    inscricoes = Inscricao.objects.filter(torneio_id=torneio_id).select_related("equipe")
    equipes = [
        {"id": i.equipe.id, "nome": i.equipe.nome}
        for i in inscricoes
    ]
    return JsonResponse({"equipes": equipes})

# def index(request):
#     return render(request, "core/index.html")
