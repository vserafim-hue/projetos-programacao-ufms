fila = []

def enfileirar(numero):
    fila.append(numero)    
    print("numero adicionado!")

def desenfileirar():
    if len(fila) > 0:
        fila.pop(0)
        print("elemento removido")
    else: 
        print("fila vazia!")

def consultar():
    if len(fila) > 0:
        print("Primeiro elemento:", fila[0])
    else:
        print("Fila vazia!")

def contar():
    print("Quantidade de elementos:", len(fila))

opcao = ""

while opcao != "0":
    print("==== MENU DA FILA ====")
    print("1 - enfileirar")
    print("2 - desenfileirar")
    print("3 - consultar")
    print("4 - contar")
    print("0 - sair")

    opcao = input("escolha uma opcao: ")
    
    if opcao == "1":
        numero = int(input("digite um numero: "))
        enfileirar(numero)

    elif opcao == "2":
        desenfileirar()

    elif opcao == "3":    
        consultar()

    elif opcao == "4":
        contar()

    elif opcao == "0":
        print("programa encerrado!")


    else:print("opcao invalida!")
        
