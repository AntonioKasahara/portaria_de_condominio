from datetime import datetime
from urllib import request
from django.shortcuts import render, redirect

from django.shortcuts import redirect, render
from django.utils import timezone

from .models import Entrega, Entrada, Funcionario, Morador, Ocorrencia
from django.shortcuts import get_object_or_404, redirect, render


def pagina_inicial(request):
    hoje = timezone.localdate()

    entradas_hoje = Entrada.objects.filter(criado_em__date=hoje)
    total_entregas = Entrega.objects.filter(criado_em__date=hoje).count()
    entradas_moradores = entradas_hoje.filter(tipo="Morador").count()
    entradas_veiculos = entradas_hoje.filter(tipo="Veículo").count()
    entradas_visitantes = entradas_hoje.filter(tipo="Visitante").count()
    total_entradas = entradas_hoje.count()
    total_ocorrencias = Ocorrencia.objects.filter(criado_em__date=hoje).count()

    # Contagens de moradores cadastrados
    total_moradores = Morador.objects.count()
    moradores_proprietarios = Morador.objects.filter(tipo_morador="Proprietário").count()
    moradores_inquilinos = Morador.objects.filter(tipo_morador="Inquilino").count()
    moradores_dependentes = Morador.objects.filter(tipo_morador="Dependente").count()

    # Contagens de funcionários cadastrados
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
        return redirect("portaria:verificacao_entradas")

    entradas = Entrada.objects.all()[:50]
    return render(request, "portaria/verificacao_entradas.html", {"entradas": entradas})


def registro_ocorrencias(request):
    if request.method == "POST":
        Ocorrencia.objects.create(
            categoria=request.POST.get("categoria", "Outro"),
            local_unidade=request.POST.get("local_unidade", "").strip(),
            status=request.POST.get("status", "Aberta"),
            descricao=request.POST.get("descricao", "").strip(),
        )
        return redirect("portaria:registro_ocorrencias")

    ocorrencias = Ocorrencia.objects.all()[:50]
    return render(request, "portaria/registro_ocorrencias.html", {"ocorrencias": ocorrencias})




def cadastro_entregas(request):
    if request.method == "POST":
        acao = request.POST.get("acao")

        if acao == "marcar_entregue":
            entrega = get_object_or_404(Entrega, pk=request.POST.get("entrega_id"))
            entrega.status = "Entregue"
            entrega.save(update_fields=["status"])
            return redirect("portaria:cadastro_entregas")

        Entrega.objects.create(
            destinatario=request.POST.get("destinatario", "").strip(),
            unidade=request.POST.get("unidade", "").strip(),
            tipo_volume=request.POST.get("tipo_volume", "Caixa / Pacote"),
            codigo_rastreio=request.POST.get("codigo_rastreio", "").strip() or "-",
            status="Aguardando retirada",
        )
        return redirect("portaria:cadastro_entregas")

    entregas = Entrega.objects.all()[:50]
    return render(request, "portaria/cadastro_entregas.html", {"entregas": entregas})


def cadastro_morador(request):
    if request.method == "POST":
        Morador.objects.create(
            nome=request.POST.get("nome", "").strip(),
            documento=request.POST.get("documento", "").strip(),
            unidade=request.POST.get("unidade", "").strip(),
            telefone=request.POST.get("telefone", "").strip(),
            tipo_morador=request.POST.get("tipo_morador", "Proprietário"),
            placa_veiculo=request.POST.get("placa_veiculo", "").strip() or "-",
        )
        return redirect("portaria:cadastro_morador")

    moradores = Morador.objects.all()
    return render(request, "portaria/cadastro_morador.html", {"moradores": moradores})


def cadastro_funcionarios(request):
    registro = None
    if request.method == "POST":
        Funcionario.objects.create(
            nome=request.POST.get("nome", "").strip(),
            documento=request.POST.get("documento", "").strip(),
            cargo=request.POST.get("cargo", "Porteiro"),
            turno=request.POST.get("turno", "Manhã"),
            telefone=request.POST.get("telefone", "").strip(),
            status=request.POST.get("status", "Ativo"),
        )
        return redirect("portaria:cadastro_funcionarios")

    funcionarios = Funcionario.objects.all()
    return render(request, "portaria/cadastro_funcionarios.html", {"funcionarios": funcionarios, "registro": registro})