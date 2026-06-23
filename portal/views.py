from django.shortcuts import render

# GET, POST, PUT, DELETE
# REQUEST <-> RESPONSE
# RENDER -> RENDERIZAR

# CRIANDO UMA VIEW PARA APRESENTAR A PÁGINA INDEX - USE FUNÇÃO
def index(request):  # É a request feita pelo usuário
    return render(
        request,
# ERRO ENCONTRADO: caminho do template incluía o prefixo templates/.
# CORREÇÃO: Django já procura automaticamente dentro da pasta templates do app.
# Davi Barreto
        'portal/index.html'
    )
