# Sistema Escolar Django
 Descrição do Projeto

Este projeto consiste em um sistema escolar desenvolvido em Django para o gerenciamento de Professores, Alunos e Aulas. O objetivo da atividade foi identificar, comentar e corrigir erros intencionais presentes no projeto para que o sistema funcionasse corretamente

## Erros Encontrados e Corrigidos

### Erro 01 – portal/models.py

Problema: O módulo `timezone` não havia sido importado, apesar de ser utilizado como valor padrão em campos de data
Correção: Foi adicionada a importação `from django.utils import timezone`

### Erro 02 – portal/models.py

Problema: O campo `matricula` do modelo `Aluno` estava definido como `IntegerField`, o que não preserva zeros à esquerda
Correção: O campo foi alterado para `CharField`

### Erro 03 – portal/views.py

Problema: O caminho do template estava definido como `templates/portal/index.html`
Correção: O caminho foi corrigido para `portal/index.html`

### Erro 04 – portal/forms.py

Problema: O modelo `Professor` era importado utilizando um caminho inválido
Correção: A importação foi alterada para `from portal.models import Professor`

### Erro 05 – portal/admin.py

Problema: O campo `especialidade` era exibido em `list_display`, mas não existe no modelo
Correção: O campo foi substituído por `disciplina`

### Erro 06 – portal/urls.py

Problema: A URL `cadastro/` apontava para uma view inexistente
Correção: A rota foi removida do arquivo de URLs

### Erro 07 – sistema/urls.py

Problema: Havia texto livre dentro de `urlpatterns`, causando erro de sintaxe
Correção: O código inválido foi removido e as URLs foram configuradas corretamente utilizando `include()`

### Erro 08 – sistema/settings.py

Problema: O aplicativo `portal` não estava registrado em `INSTALLED_APPS`
Correção: O app `portal` foi adicionado à lista de aplicativos instalados

## Como Executar o Projeto

1. Criar e ativar o ambiente virtual: (Esse daqui foi mais para eu n me perder também kkkk)

   python -m venv venv
   venv\Scripts\activate

2. Instalar o Django:
   
   pip install django

3. Executar as migrações:

   python manage.py makemigrations
   python manage.py migrate

4. Iniciar o servidor:

   python manage.py runserver

5. Acessar no navegador:

   http://127.0.0.1:8000/
   
## Aluno

Davi Barreto Vicente Martins
