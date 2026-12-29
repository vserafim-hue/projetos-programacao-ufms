def cadastrar_produtos():
    n = int(input())
    lista = []

    for _ in range(n):
        nome = input()
        preco = float(input())

        ja_existe = False
        for item in lista:
            if item[0] == nome:
                ja_existe = True
                break

        if ja_existe:
            print("Produto já cadastrado")
        else:
            lista.append([nome, preco])

    return lista


def buscar_produtos(lista):
    while True:
        nome = input()

        if nome == "Fim":
            break

        encontrado = False
        for item in lista:
            if item[0] == nome:
                print(item[1])
                encontrado = True
                break

        if not encontrado:
            print("Produto não cadastrado")


# Programa principal
produtos = cadastrar_produtos()
buscar_produtos(produtos)
