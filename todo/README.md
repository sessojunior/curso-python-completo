# Projeto TO-DO List

Projeto de uma lista de tarefas, onde o usuário pode adicionar, remover e visualizar suas tarefas diárias.

O projeto é desenvolvido em Python e utiliza uma interface de linha de comando para interação com o usuário.

O objetivo é praticar conceitos de programação, como listas, funções e controle de fluxo.

## Requisitos

1. Tela principal com opções para adicionar, remover e visualizar tarefas.
2. Função para listar, visualizar, adicionar, alterar e remover uma nova tarefa à lista.
3. Exibir a quantidade de tarefas pendentes e concluídas.
4. Permitir marcar uma tarefa como concluída.
5. Salvar as tarefas em um arquivo para persistência dos dados.

## Campos de preenchimento

- Título da tarefa
- Descrição da tarefa
- Prioridade (baixa, média, alta)
- Concluído (sim/não)
- Data de criação
- Data de conclusão (opcional)

## Funcionalidades

- Adicionar tarefa
- Listar todas as tarefas
- Alterar tarefa
- Remover tarefa
- Exibir quantidade de tarefas pendentes e concluídas
- Sair

# Banco de dados

tarefas:

- id (int, primary key)
- titulo (string)
- descricao (string)
- prioridade (string)
- concluido (boolean)
- data_criacao (datetime)
- data_conclusao (datetime, opcional)
