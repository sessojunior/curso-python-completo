# Configuração

## Comandos do Git para Configuração

```bash
git config --global user.name "Seu Nome" # Configura o nome de usuário globalmente

git config --global user.email "nome@email.com" # Configura o email globalmente





```

## Comandos do Git

```bash
git init # Inicializa um repositório Git
git add . # Adiciona todos os arquivos ao estágio de preparação
git commit -m "Mensagem do commit" # Realiza um commit com uma mensagem
git status # Verifica o status dos arquivos no repositório
git log # Exibe o histórico de commits
git branch # Lista as branches existentes
git branch nome-da-branch # Cria uma nova branch
git checkout nome-da-branch # Muda para a branch especificada
git checkout -b nome-da-branch # Cria uma nova branch e muda para ela

git merge nome-da-branch # Mescla a branch especificada na branch atual
git push origin nome-da-branch # Envia a branch para o repositório remoto

git remote add origin nome-do-repositorio.git # Adiciona um repositório remoto
git remote -v # Verifica os repositórios remotos configurados
git push -u origin master # Envia a branch master para o repositório remoto e define a branch upstream

```