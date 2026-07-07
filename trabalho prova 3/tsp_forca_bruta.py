import math
import time


def distancia(c1, c2):
    x1, y1 = c1
    x2, y2 = c2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def matriz_distancias(cidades):
    n = len(cidades)
    matriz = []

    for i in range(n):
        linha = []
        for j in range(n):
            linha.append(distancia(cidades[i], cidades[j]))
        matriz.append(linha)

    return matriz


def calcular_custo(rota, matriz):
    custo = 0
    atual = 0

    for cidade in rota:
        custo += matriz[atual][cidade]
        atual = cidade

    custo += matriz[atual][0]

    return custo


def permutar(vetor, inicio, matriz, melhor):
    if inicio == len(vetor):

        custo = calcular_custo(vetor, matriz)

        if custo < melhor["custo"]:
            melhor["custo"] = custo
            melhor["rota"] = vetor.copy()

        return

    for i in range(inicio, len(vetor)):

        vetor[inicio], vetor[i] = vetor[i], vetor[inicio]

        permutar(vetor, inicio + 1, matriz, melhor)

        vetor[inicio], vetor[i] = vetor[i], vetor[inicio]


def tsp_forca_bruta(cidades):

    matriz = matriz_distancias(cidades)

    vetor = []

    for i in range(1, len(cidades)):
        vetor.append(i)

    melhor = {
        "custo": float("inf"),
        "rota": []
    }

    inicio = time.perf_counter()

    permutar(vetor, 0, matriz, melhor)

    fim = time.perf_counter()

    rota = [0] + melhor["rota"] + [0]

    return {
        "rota": rota,
        "distancia": melhor["custo"],
        "tempo": fim - inicio
    }