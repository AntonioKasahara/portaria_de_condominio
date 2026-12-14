from django import forms    
from .models import Entrega, Entrada, Funcionario, Morador, Ocorrencia

class EntregaForm(forms.ModelForm): 
    class Meta:
        model = Entrega
        fields = ['destinatario', 'unidade', 'tipo_volume', 'codigo_rastreio', 'status']

class OcorrenciaForm(forms.ModelForm):
    class Meta:
        model = Ocorrencia
        fields = ['categoria', 'local_unidade', 'status', 'descricao']

class MoradorForm(forms.ModelForm):
    class Meta:
        model = Morador
        fields = ['nome', 'documento', 'unidade']   

class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = ['nome', 'documento', 'cargo']

class EntradaForm(forms.ModelForm):
    class Meta:
        model = Entrada
        fields = ['tipo', 'nome', 'documento_placa', 'destino']        