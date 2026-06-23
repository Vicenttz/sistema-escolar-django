from django import forms

# ERRO ENCONTRADO: importação do model utilizando caminho inválido.
# CORREÇÃO: importação realizada pelo caminho completo do app.
#Davi Barreto
from portal.models import Professor

class ProfessorForm(forms.ModelForm):
    class Meta:  # A classe meta serve para configurar o form
        model = Professor  # Define o model que o form representa
        fields = ['nome', 'sobrenome', 'email', 'telefone', 'registro',]
