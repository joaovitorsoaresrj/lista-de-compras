import os
opcao = ""
lista_de_compras = []
i = 0

inserir_itens = True
continuar_inserindo_itens = True

def exibir_cabecalho(): 
    print("-"*40)
    print(" "*5 + "Bem vindo a lista de compras" + " "*5)
    print("-"*40)
    print("Selecione uma opção")

def limpar_tela():
    os.system("cls")

exibir_cabecalho()

while True:

    inserir_itens = True
    continuar_inserindo_itens = True

    opcao = input("\nDigite\n" \
    "'i' para inserir produto\n" \
    "'a' para apagar produto \n" \
    "'l' para listar \n"
    "'s' para sair\n"
    "Opção: ").lower()

    if opcao == "i":

        while inserir_itens:
            item = input("Digite o produto: ")
            lista_de_compras.append(item)
            limpar_tela()
            print(f"{item} foi inserido na lista.")
            print("Itens da lista: ")
            for itens in lista_de_compras:
                print(itens)
            # print(lista_de_compras)
            while continuar_inserindo_itens:
                continuar = input("Deseja continuar inserindo produtos? (s/n) ").lower()
                if continuar == "s":
                    break
                elif continuar == "n":
                    limpar_tela()
                    exibir_cabecalho()
                    inserir_itens = False
                    break 
                else:
                    print("Comando inválido")
                    continue

    elif opcao == "a":

        if len(lista_de_compras) == 0:
            print("A lista está vazia, não há nada para apagar.\n Escolha outra opção")
            continue
        print("\nLista de compras: ")

        for indice, item in enumerate(lista_de_compras):
            print(indice,item)

        try:
            indice = int(input("Digite o índice para remover: "))
            removido = lista_de_compras.pop(indice)
            print(f"{removido} com sucesso.")
        except ValueError:
            print("Por favor, digite um número inteiro.")
        except IndexError:
            print("Esse índice não existe na lista.")

    elif opcao == "l":
        while True:

            limpar_tela()

            if len(lista_de_compras) == 0:
                print("A lista está vazia.\nEscolha outra opção: ")
                break
            else:
                print("\n Lista de Compras: ")
                for indice, item in enumerate(lista_de_compras):
                    print(indice, item)
            
                acao = input("\nDigite:\n" \
                " 'a' para apagar\n" \
                " 'i' para inserir\n" \
                " 's' para sair do listar\n"
                "Opção: ").lower()

                if acao == "a":
                    
                    if len(lista_de_compras) == 0:
                        print("Lista vazia.")
                        continue

                    try:
                        indice = int(input("Digite o índice para remover: "))
                        removido = lista_de_compras.pop(indice)
                    except ValueError:
                        print("Digite um número válido.")
                    except IndexError:
                        print("Índice não existe.")
                elif acao == "i":
                    
                    item = input("Digite o produto: ")
                    lista_de_compras.append(item)
                    limpar_tela()
                    print("Produto inserido.")
                    continue

                elif acao == "s":
                    limpar_tela()
                    exibir_cabecalho()
                    break
                else:
                    print("Comando inválido.")
                    continue

    elif opcao == "s":
        print("Saindo do programa...")
        break
    else:
        print("Comando inválido.")



