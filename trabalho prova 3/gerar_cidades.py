import random

def gerar_cidades(num_cidades):
    
    cidades = []
    for _ in range(num_cidades):
        # Gera coordenadas X e Y aleatórias entre 0 e 100
        x = random.randint(0, 100)
        y = random.randint(0, 100)
        cidades.append((x, y))
    return cidades