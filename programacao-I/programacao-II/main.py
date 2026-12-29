def soma(numero):
    if numero == 1:
        return 1
    else:
        return numero + soma(numero - 1)


numero = int(input("Digite um numero natural: "))

resultado = soma(numero)

print("A soma dos numeros naturais é:", resultado)
    
