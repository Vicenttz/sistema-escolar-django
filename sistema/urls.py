from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # ERRO ENCONTRADO: havia texto livre dentro do urlpatterns, causando SyntaxError.
    # CORREÇÃO: configurado include para utilizar as rotas do app portal.
    #Davi Barreto
    path('', include('portal.urls')),
]


# Verbos HTTP - FRONTEND <-> BACKEND
#  GET -> www.escola.com -> Exiba a página home da escola.
#  POST -> www.escola.com/cadastro -> Cadastrando um novo usuário.
#  PUT -> www.escola.com/logado/alterar/1 -> Alterando o dado do usuário.
#  DELETE -> www.escola.com/logado/deletar/1 -> Deletando um usuário.
