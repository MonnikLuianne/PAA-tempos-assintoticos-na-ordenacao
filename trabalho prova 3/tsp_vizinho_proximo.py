import time
import math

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

def tsp_vizinho_proximo(cidades):
    n = len(cidades)
    matriz = matriz_distancias(cidades)
    
    inicio = time.perf_counter()
    
    cidade_atual = 0
    rota = [cidade_atual]
    
    visitadas = set()
    visitadas.add(cidade_atual)
    
    custo_total = 0
    
    for _ in range(n - 1):
        proxima_cidade = -1
        menor_distancia = float('inf')
        
        for vizinho in range(n):
            if vizinho not in visitadas:
                dist = matriz[cidade_atual][vizinho]
                if dist < menor_distancia:
                    menor_distancia = dist
                    proxima_cidade = vizinho
        
        rota.append(proxima_cidade)
        visitadas.add(proxima_cidade)
        custo_total += menor_distancia
        cidade_atual = proxima_cidade
        
    rota.append(0)
    custo_total += matriz[cidade_atual][0]
    
    fim = time.perf_counter()
    
    return {
        "rota": rota,
        "distancia": custo_total,
        "tempo": fim - inicio
    }