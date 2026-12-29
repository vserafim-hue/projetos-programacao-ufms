def calcular_combustivel(distancia, consumo_medio):
    return distancia / consumo_medio

tempo = float(input())
velocidade = float(input())
consumo_medio = float(input())

distancia = tempo * velocidade

combustivel = calcular_combustivel(distancia, consumo_medio)

print(combustivel)
