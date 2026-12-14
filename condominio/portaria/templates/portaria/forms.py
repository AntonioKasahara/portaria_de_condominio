from django import forms
from .models import Funcionario, Morador

class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = ["nome", "documento", "cargo", "turno"]
class MoradorForm(forms.ModelForm):
    class Meta:
        model = Morador
        fields = ["nome", "cpf", "telefone", "apartamento", "possui_veiculo", "placa", 
"modelo_cor"]