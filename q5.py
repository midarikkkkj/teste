#dicionario
pessoas = {

}
pessoas["nome"] = input("digite seu nome: ")
pessoas["idade"] = int(input("digite sua idade: "))
pessoas["curso"] = input("digite seu curso: ")

for chave, valor in pessoas.items():
    print(chave, ":" , valor)
