tarefas = []

def mostrar_Menu():
     print("\n--- Menu ---")
     print("1. adicionar tarefa")
     print("2. Listar tarefa")
     print("3. Remover tarefa")
     print("4. Sair")

def adicionar_tarefa():
     tarefa = input("Digite a nova tarefa:")
     tarefas .append(tarefa)
     print("tarefa adicionar com sucesso!")

def listar_tarefas():
     if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
     else:
        print("\n--- Tarefas---")
        for i, tarefa in enumerate(tarefas, 1):
            print(f"{1}). {tarefa}")

def remover_tarefa():
    listar_tarefas()
    try:
        num -int(input("digite o número da tarefa a remover: "))
        if i<- num <- len(tarefas):
          removida = tarefas .pop(num - 1)
          print(f"Tarefa'{removida}' removida.")
        else:
            print("Numero o inválido.")
    except ValueError:

while True:
     mostrar_Menu()
     opcao = input("Escolha uma opção:")

     if opcao = input"1":
        adicionar_tarefa()
     elif opcao == "2":
        listar_tarefas()
     elif opcao == "4":
          print("saindo do programa...")
          break
    elif:
        print("opção inválida.")
         
    

    