# venv

# O ambiente virtual (venv) é uma ferramenta que permite criar um ambiente isolado para projetos Python.
# Ele é útil para gerenciar dependências e evitar conflitos entre pacotes em diferentes projetos.

# Para criar um ambiente virtual, você pode usar o seguinte comando no terminal:
# python -m venv nome_do_ambiente

# Para ativar o ambiente virtual, use o comando apropriado para o seu sistema operacional:

# No Windows:
# nome_do_ambiente\Scripts\activate

# No macOS/Linux:
# source nome_do_ambiente/bin/activate

# Depois de ativar o ambiente virtual, você pode instalar pacotes usando pip, e eles serão instalados apenas nesse ambiente.

# Para instalar libs no Python, mas no ambiente virtual, use o comando:
# pip install nome_do_pacote
# Ou use o comando abaixo:
# pythpon -m pip install nome_do_pacote

# requeriments.txt
# Esse arquivo é útil para compartilhar as dependências do projeto com outras pessoas ou 
# para configurar o ambiente em servidores de produção.

# Para instalar todas as dependências listadas em um arquivo requirements.txt, use o comando:
# pip install -r requirements.txt

# Esse arquivo requirements.txt deve conter uma lista de pacotes e suas versões, por exemplo:
# numpy==1.21.0
# pandas==1.3.0
# requests==2.25.1

# Para listar os módulos instalados no ambiente virtual, use o comando:
# pip list

# Para remover um pacote do ambiente virtual, use o comando:
# pip uninstall nome_do_pacote
