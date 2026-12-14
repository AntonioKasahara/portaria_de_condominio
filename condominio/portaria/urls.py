from django.urls import path
from . import views

app_name = "portaria"

urlpatterns = [
    path("", views.pagina_inicial, name="pagina_inicial"),
    path("entradas/verificacao/", views.verificacao_entradas, name="verificacao_entradas"),
    # Moradores
    path("moradores/", views.cadastro_morador, name="cadastro-morador"),
    path("moradores/cadastro/", views.cadastro_morador, name="cadastro_morador"),
    path("moradores/editar/<int:pk>/", views.cadastro_morador, name="editar-morador"),
    path("moradores/excluir/<int:pk>/", views.excluir_morador, name="excluir-morador"),
    # Funcionários
    path("funcionarios/", views.cadastro_funcionarios, name="cadastro-funcionarios"),
    path("funcionarios/cadastro/", views.cadastro_funcionarios, name="cadastro_funcionarios"),
    path("funcionarios/editar/<int:pk>/", views.cadastro_funcionarios, name="editar-funcionario"),
    path("funcionarios/excluir/<int:pk>/", views.excluir_funcionario, name="excluir-funcionario"),
    # Entregas
    path("entregas/", views.cadastro_entregas, name="cadastro-entregas"),
    path("entregas/cadastro/", views.cadastro_entregas, name="cadastro_entregas"),
    path("entregas/retirar/<int:pk>/", views.retirar_entrega, name="retirar-entrega"),
    # Ocorrências
    path("ocorrencias/", views.registro_ocorrencias, name="registro-ocorrencias"),
    path("ocorrencias/registro/", views.registro_ocorrencias, name="registro_ocorrencias"),
    path("ocorrencias/resolver/<int:pk>/", views.resolver_ocorrencia, name="resolver-ocorrencia"),
]