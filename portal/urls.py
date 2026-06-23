from django.urls import path

from portal import views

# exemplo: path('index/', views.index)

# ERRO ENCONTRADO: URL apontava para uma view inexistente.
# CORREÇÃO: rota removida porque a função cadastro não foi implementada.
#Davi Barreto
urlpatterns = [
    path('', views.index),
    path('index/', views.index),
]

# Verbos HTTP - FRONTEND <-> BACKEND
#  GET -> www.escola.com -> Exiba a página home da escola.
#  POST -> www.escola.com/cadastro -> Cadastrando um novo usuário.
#  PUT -> www.escola.com/logado/alterar/1 -> Alterando o dado do usuário.
#  DELETE -> www.escola.com/logado/deletar/1 -> Deletando um usuário.
