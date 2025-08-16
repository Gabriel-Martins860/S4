# lista para armazenar os dados
estudantes=[]
professores=[]
disciplinas=[]
turmas=[]
matriculas=[]


# mostrar menu principal
def menu_principal():
    print("\n ---- Menu principal ----")
    print("1. Estudantes")
    print("2. Professores")
    print("3. Disciplinas")
    print("4. Turmas")
    print("5. Matriculas")
    print("0. Sair")

    opcao = input("Escolha uma opção:")
    return opcao

# mostrar o menu de operações
def menu_operacoes(tipo):
    while True:
        print(f"\n ---- Menu de operações({tipo})----")
        print("1. Listar")
        print("2. Adicionar")
        print("3. Atualizar")
        print("4. Excluir")
        print("5. Voltar ao menu principal")

        opcao = input("Digite uma opção válida: ")
        print(f"Voce escolheu a opção:{opcao}")

        if opcao=="1":
            listar(tipo)
        elif opcao=="2":
            adicionar(tipo)
        elif opcao=="3":
            atualizar(tipo)
        elif opcao =="4":
            excluir(tipo)
        elif opcao=="5":
            break
        else:
            print("opção inválida, tente novamente!")

        #Funçoes do crud
        def listar(tipo):
            lista=obter_lista(tipo)
            if not lista:
                print(f"\n --Lista de{tipo} --")
                print("A lista está vazia.")
            else:
                print("A lista contém esses elementos: ")
                for item in lista:
                    print(item)

        def adicionar(tipo):
            lista = obter_lista(tipo)
            item = input(f"Digite o nome do {tipo[:-1]}:").strip().title()
            lista.append(item)
            print(f"{tipo[:-1]}: adicionado(a) com sucesso!!")

        def atualizar(tipo):
            lista = obter_lista(tipo)
            listar(tipo)
            antigo = input("Digite o nome que deseja atualizar: ").strip().title()
# o 'antigo' seria o que era antes de atualizar
            if antigo in lista:
                novo = input("Digite o seu novo nome: ").strip().title()
                index = lista.index(antigo)
                lista[index] = novo
                print("Atualizado com sucesso!!")
            else:
                print(f"{tipo[:-1]} não encontrado(a)!!")

        def excluir(tipo):
            lista= obter_lista(tipo)
            listar(tipo)
            item = input("Digite o nome que deseja excluir: ").strip().title()

            if item in lista:
                lista.remove(item)
                print("Excluido com sucesso!")
            else:
                print(f"{tipo[:-1]} não encontrado(a)")

#função para mostrar o 'tipo' para cada função selecionada anteriormente
        def obter_lista(tipo):
            if tipo == "Estudantes":
                return estudantes
            elif tipo == "Professores":
                return professores
            elif tipo == "Disciplinas":
                return disciplinas
            elif tipo == "Turmas":
                return turmas
            elif tipo == "Matrículas":
                return matriculas
            print("Bem vindo ao menu de operações!")

#antes fazia uma def para cada entidade, agora com esse formna de retornar o nome da entidade, não é mais necessário estender-se tento.

#mostrar menu de operações
        while True:
            opcao=menu_principal()
            print(f"Voce escolheu a opção:{opcao}")

            if opcao=="0":
                print("Saindo do sistema...")
                break
            elif opcao=="1":
                menu_operacoes("Estudantes")
            elif opcao == "2":
                menu_operacoes("Professores")
            elif opcao == "3":
                menu_operacoes("Turmas")
            elif opcao == "4":
                menu_operacoes("Disciplinas")
            elif opcao == "5":
                menu_operacoes("Matrículas")
            else:
                print("opção inválida, tente novamente.")


