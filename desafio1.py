def ConsultarSaldo(saldo):
    print(f"seu saldo atual é {saldo}")
    

def Depositar(saldo):
    try:
        valor = float(input("Digite o valor que deseja depositar: "))
        if valor > 0:
            saldo = saldo + valor
            print("depósito realizado")

        else:
            print("Valor inválido.")
    except ValueError:
        print("Digite um numero válido ou um valor até 1.000")
    
    return saldo

def Sacar(saldo):
    try:
        valor = float(input("Digite o valor que deseja sacar: "))
        if valor > saldo:
            print("saldo insuficiente")
        
        else:
            saldo = saldo - valor
            print("saque realizado com sucesso")
    except ValueError:
        print("valor inválido")
    
    return saldo





saldo = 1000

while True:
    print("\n+++++++++ CAIXA ELETRÔNICO +++++++++")
    print("1 - saldo")
    print("2 - depositar")
    print("3 - sacar")
    print("4 - sair")

    opcao = int(input(" escolha uma das opções a seguir: "))
    if opcao == 1:
        ConsultarSaldo(saldo)
    elif opcao == 2:
        saldo = Depositar(saldo)
    elif opcao == 3:
        saldo = Sacar(saldo)
    elif opcao == 4:
        print("saindo")
        break
    else:
        print("opção inválida")