def ParouImpar(numero):
    if numero % 2 == 0:
        return "numero Par"
    else:
        return "numero Impar"
    
n = int(input("digite um número: "))
print(ParouImpar(n))