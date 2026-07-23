def divisao(num1, num2):
    try:
        return num1 / num2
    except TypeError:
        return ("erro, ultilize apenas numeros")
    except ZeroDivisionError:
        return ("impossivel dividir por zero")
    except ValueError:
        return ("valor incompativel")
numero1 = float(input("digite o primeiro numero: "))
numero2 = float(input("digite o segundo numero:"))
print("Resultado da divisão é:" , divisao(numero1, numero2))

print(divisao(4 , "a" ))