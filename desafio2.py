#lista
def adicionar_items(lista):
    item1 = input("digite um item que deseja comprar: ")
    item2 = input("digite outro item: ")
    item3 = input("digite mais um item: ")
    lista.append(item1)
    lista.append(item2)
    lista.append(item3)
    print(f"items adicionados com sucesso :)")
    return lista

def ListarProdutos(lista):
        if len(lista) > 0:
            print("sua lista é: ")
        
            for i in lista:
                print(i)
        
        else:
            print("a lista esta vazia")


def RemoverProduto(lista):
    remover = input("digite os items que deseja remover: ")
    if remover in lista:

        lista.remove(remover)
        print("item removido")

    else:
        print("produto não foi encontrado")
    return lista


lista = []

while True:
    print("==== COMERCIO MIAU ====")
    print("1 - adicionar produto")
    print("2 - listar produto")
    print("3 - remover produto")
    print("4 - encerrar lista")


    opcao = int(input("escolha uma das opções abaixo: "))
    
    if opcao == 1:
        adicionar_items(lista)

    elif opcao == 2:
        ListarProdutos(lista)

    elif opcao == 3:
        RemoverProduto(lista)
    
    elif opcao == 4:
        print("obrigada por comprar >.<")
        break
    
    else:
        print("algo deu errado, tente novamente.")