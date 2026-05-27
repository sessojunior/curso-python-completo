# Script de lista de tarefas usando SQLite
from database import adicionar_tarefa, concluir_tarefa, excluir_tarefa, listar_tarefas

def main():
    print("Bem-vindo à sua lista de tarefas!")
    menu()

def menu():
    while True:
        print("\nMenu:")
        print("1. Adicionar tarefa")
        print("2. Concluir tarefa")
        print("3. Excluir tarefa")
        print("4. Listar tarefas")
        print("5. Sair")
        escolha = input("Escolha uma opção: ")
        if escolha == '1':
            adicionar()
        elif escolha == '2':
            concluir()
        elif escolha == '3':
            excluir()
        elif escolha == '4':
            listar()
        elif escolha == '5':
            sair()
        else:
            print("Opção inválida. Tente novamente.")

def adicionar():
    titulo = input("Título da tarefa: ")
    descricao = input("Descrição da tarefa: ")
    prioridade = input("Prioridade (baixa, média, alta): ")
    adicionar_tarefa(titulo, descricao, prioridade)
    print("Tarefa adicionada com sucesso!")

def concluir():
    tarefa_id = int(input("ID da tarefa a concluir: "))
    concluir_tarefa(tarefa_id)
    print("Tarefa concluída com sucesso!")

def excluir():
    tarefa_id = int(input("ID da tarefa a excluir: "))
    excluir_tarefa(tarefa_id)
    print("Tarefa excluída com sucesso!")
    
def listar():
    status = input("Deseja listar tarefas (concluidas, pendentes ou todas)? ")
    tarefas = listar_tarefas(status)
    for tarefa in tarefas:
        print(f"ID: {tarefa[0]}, Título: {tarefa[1]}, Descrição: {tarefa[2]}, Prioridade: {tarefa[3]}, Concluída: {'Sim' if tarefa[4] else 'Não'}, Data de Criação: {tarefa[5]}, Data de Conclusão: {tarefa[6]}")

def sair():
    print("Saindo da aplicação. Até mais!")
    exit()

if __name__ == '__main__':
    main()