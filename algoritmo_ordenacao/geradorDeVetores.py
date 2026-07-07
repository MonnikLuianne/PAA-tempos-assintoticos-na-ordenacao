import random

def gerar_vetores(tamanho, quantidade=5):
    vetores = []
    for _ in range(quantidade):
        vetor = [random.randint(0, 100000) for _ in range(tamanho)]
        vetores.append(vetor)
    return vetores