from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import EntregaForm, FuncionarioForm, MoradorForm, OcorrenciaForm
from .models import Entrega, Entrada, Funcionario, Morador, Ocorrencia


def pagina_inicial(request):
    hoje = timezone.localdate()

    entradas_hoje = Entrada.objects.filter(criado_em__date=hoje)
    total_entregas = Entrega.objects.filter(criado_em__date=hoje).count()
    entradas_moradores = entradas_hoje.filter(tipo="Morador").count()
    entradas_veiculos = entradas_hoje.filter(tipo="Veículo").count()
    entradas_visitantes = entradas_hoje.filter(tipo="Visitante").count()
    total_entradas = entradas_hoje.count()
    total_ocorrencias = Ocorrencia.objects.filter(criado_em__date=hoje).count()

    total_moradores = Morador.objects.count()
    moradores_proprietarios = Morador.objects.filter(tipo_morador="Proprietário").count()
    moradores_inquilinos = Morador.objects.filter(tipo_morador="Inquilino").count()
    moradores_dependentes = Morador.objects.filter(tipo_morador="Dependente").count()

    total_funcionarios = Funcionario.objects.count()
    funcionarios_ativos = Funcionario.objects.filter(status="Ativo").count()
    funcionarios_ferias = Funcionario.objects.filter(status="Férias").count()
    funcionarios_afastados = Funcionario.objects.filter(status="Afastado").count()

    contexto = {
        "total_entregas": total_entregas,
        "entradas_moradores": entradas_moradores,
        "entradas_veiculos": entradas_veiculos,
        "entradas_visitantes": entradas_visitantes,
        "total_entradas": total_entradas,
        "total_ocorrencias": total_ocorrencias,
        "total_moradores": total_moradores,
        "moradores_proprietarios": moradores_proprietarios,
        "moradores_inquilinos": moradores_inquilinos,
        "moradores_dependentes": moradores_dependentes,
        "total_funcionarios": total_funcionarios,
        "funcionarios_ativos": funcionarios_ativos,
        "funcionarios_ferias": funcionarios_ferias,
        "funcionarios_afastados": funcionarios_afastados,
    }
    return render(request, "portaria/index.html", contexto)


def verificacao_entradas(request):
    if request.method == "POST":
        Entrada.objects.create(
            tipo=request.POST.get("tipo", "Visitante"),
            nome=request.POST.get("nome", "").strip(),
            documento_placa=request.POST.get("documento_placa", "").strip() or "-",
            destino=request.POST.get("destino", "").strip(),
        )
        messages.success(request, "Entrada registrada com sucesso.")
        return redirect("portaria:verificacao_entradas")

    entradas = Entrada.objects.all()[:50]
    return render(request, "portaria/verificacao_entradas.html", {"entradas": entradas})


def registro_ocorrencias(request):
    form = OcorrenciaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Ocorrência registrada no livro do turno!")
        return redirect("portaria:registro-ocorrencias")
    abertas = Ocorrencia.objects.filter(resolvida=False).order_by("-data_registro")
    resolvidas = Ocorrencia.objects.filter(resolvida=True).order_by("-data_registro")[:10]
    return render(
        request,
        "portaria/registro_ocorrencias.html",
        {"form": form, "abertas": abertas, "resolvidas": resolvidas},
    )


def resolver_ocorrencia(request, pk):
    if request.method == "POST":
        ocorrencia = get_object_or_404(Ocorrencia, pk=pk)
        ocorrencia.resolvida = True
        ocorrencia.save(update_fields=["resolvida"])
        messages.success(request, "Ocorrência encerrada com sucesso.")
    return redirect("portaria:registro-ocorrencias")


def cadastro_entregas(request):
    form = EntregaForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            entrega = form.save(commit=False)
            entrega.retirada = False
            entrega.status = "Aguardando retirada"
            entrega.save()
            messages.success(request, "Encomenda registrada na portaria!")
            return redirect("portaria:cadastro-entregas")
        messages.error(request, "Confira os campos do formulário.")

    pendentes = Entrega.objects.filter(retirada=False).order_by("-data_recebimento")
    retiradas = Entrega.objects.filter(retirada=True).order_by("-data_recebimento")[:10]
    entregas = Entrega.objects.all()[:50]
    return render(
        request,
        "portaria/cadastro_entregas.html",
        {
            "form": form,
            "pendentes": pendentes,
            "retiradas": retiradas,
            "entregas": entregas,
        },
    )


def retirar_entrega(request, pk):
    if request.method == "POST":
        entrega = get_object_or_404(Entrega, pk=pk)
        entrega.retirada = True
        entrega.save(update_fields=["retirada"])
        messages.success(request, f"Entrega de {entrega.morador} marcada como retirada.")
    return redirect("portaria:cadastro-entregas")


def cadastro_funcionarios(request, pk=None):
    instancia = get_object_or_404(Funcionario, pk=pk) if pk else None
    form = FuncionarioForm(request.POST or None, instance=instancia)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Dados do funcionário salvos com sucesso!")
        return redirect("portaria:cadastro-funcionarios")
    funcionarios = Funcionario.objects.all().order_by("nome")
    return render(
        request,
        "portaria/cadastro_funcionarios.html",
        {"form": form, "funcionarios": funcionarios, "editando": instancia},
    )


def excluir_funcionario(request, pk):
    if request.method == "POST":
        get_object_or_404(Funcionario, pk=pk).delete()
        messages.success(request, "Funcionário removido do sistema.")
    return redirect("portaria:cadastro-funcionarios")


def cadastro_morador(request, pk=None):
    instancia = get_object_or_404(Morador, pk=pk) if pk else None
    form = MoradorForm(request.POST or None, instance=instancia)
    if request.method == "POST" and form.is_valid():
        morador = form.save(commit=False)
        morador.possui_veiculo = request.POST.get("morador_possui_veiculo") == "sim"
        if not morador.possui_veiculo:
            morador.placa = ""
            morador.modelo_cor = ""
        morador.save()
        messages.success(request, "Dados do morador salvos com sucesso!")
        return redirect("portaria:cadastro-morador")
    moradores = Morador.objects.all().order_by("unidade", "nome")
    return render(
        request,
        "portaria/cadastro_morador.html",
        {"form": form, "moradores": moradores, "editando": instancia},
    )


def excluir_morador(request, pk):
    if request.method == "POST":
        get_object_or_404(Morador, pk=pk).delete()
        messages.success(request, "Morador removido do sistema.")
    return redirect("portaria:cadastro-morador")