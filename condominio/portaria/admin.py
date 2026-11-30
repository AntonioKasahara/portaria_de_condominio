from django.contrib import admin

from .models import Entrega, Entrada, Funcionario, Morador, Ocorrencia


@admin.register(Entrega)
class EntregaAdmin(admin.ModelAdmin):
    list_display = ("horario", "destinatario", "unidade", "tipo_volume", "codigo_rastreio", "status", "criado_em")
    list_filter = ("status", "tipo_volume", "criado_em")
    search_fields = ("destinatario", "unidade", "codigo_rastreio")
    date_hierarchy = "criado_em"
    ordering = ("-criado_em",)
    actions = ["marcar_como_entregue"]

    @admin.action(description="Marcar entregas selecionadas como Entregue")
    def marcar_como_entregue(self, request, queryset):
        atualizadas = queryset.update(status="Entregue")
        self.message_user(
            request,
            f"{atualizadas} entrega(s) marcada(s) como Entregue."
        )


@admin.register(Entrada)
class EntradaAdmin(admin.ModelAdmin):
    list_display = ("horario", "tipo", "nome", "documento_placa", "destino", "criado_em")
    list_filter = ("tipo", "criado_em")
    search_fields = ("nome", "documento_placa", "destino")
    date_hierarchy = "criado_em"
    ordering = ("-criado_em",)


@admin.register(Ocorrencia)
class OcorrenciaAdmin(admin.ModelAdmin):
    list_display = ("horario", "categoria", "local_unidade", "status", "criado_em")
    list_filter = ("categoria", "status", "criado_em")
    search_fields = ("local_unidade", "descricao")
    date_hierarchy = "criado_em"
    ordering = ("-criado_em",)


@admin.register(Morador)
class MoradorAdmin(admin.ModelAdmin):
    list_display = ("nome", "unidade", "tipo_morador", "telefone", "placa_veiculo", "documento")
    list_filter = ("tipo_morador",)
    search_fields = ("nome", "unidade", "documento", "telefone", "placa_veiculo")
    ordering = ("nome",)


@admin.register(Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ("nome", "cargo", "turno", "status", "telefone", "documento")
    list_filter = ("cargo", "turno", "status")
    search_fields = ("nome", "documento", "telefone")
    ordering = ("nome",)