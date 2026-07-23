soma = 0  
valor = ""

while valor != 0:
    valor = int(input("digite um número (0 para sair): "))

    soma += valor #é o mesmo que soma = soma + valor
   
print(f"A soma dos valores que voce digitou é {soma}")