def cadastrar_livros(livros):

    livro = {
        "nome" : "" ,
        "autor" : "" ,
        "ano" : ""

}



    livro ["nome"] = input("escreva o nome do livro: ")
    livro["autor"] = input("escreva o nome do autor: ")
    livro["ano"] = int(input("digite o ano de lançamento desse livro: "))

    livros.append(livro)
    
    print("livro cadastrado com sucesso!")

def listar_livros(livros):
    if len(livros) > 0:
        
            print("os livros cadastrados são esses: ")

            for livro in livros:
                print(f"Nome: {livro['nome']}")
                print(f"Autor: {livro['autor']}")
                print(f"Ano: {livro['ano']}")
    
    else:
        print("nenhum livro foi encontrado")

def buscar_livro(livros):
        nome = input("digite o nome do livro que voce quer: ")

        for livro in livros:
            
            if livro["nome"] == nome:
                print("livro encontrado! aqui está suas informações:")
                print(f"Nome: {livro['nome']}")
                print(f"Autor: {livro['autor']}")
                print(f"Ano: {livro['ano']}")
                return

            else:
                print("o livro pesquisado nao está disponivel :/")


def remover_livro(livros):
    nome = input("digite o nome do livro que deseja remover: ")

    for livro in livros:
         if livro["nome"] == nome:
            livros.remove(livro)
            print("livro removido")
            return
    else:
        print("livro nao foi encontrado")




livros = []

while True:
    print("\n .........seja bem vindo!...........")
    print("1 - cadastar livros")
    print("2 - listar livros")
    print("3 - buscar livro")
    print("4 - remover livro")
    print("5 - sair")

    opcao = int(input("escolha uma das opções acima: "))
    if opcao == 1:
        cadastrar_livros(livros)

    elif opcao == 2:
        listar_livros(livros)

    elif opcao == 3:
        buscar_livro(livros)

    elif opcao == 4:
        remover_livro(livros)

    elif opcao == 5:
        print("saindo")
        break
    
    else:
        print("aldo deu errado")