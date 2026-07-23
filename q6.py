def CalcularMedia(n1, n2):
    return (n1 + n2) / 2

nota1 = float(input("digite uma nota: "))
nota2 = float(input("digite nota: "))
resultado = CalcularMedia(nota1, nota2)
print("a media é:" , resultado)