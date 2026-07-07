def max_subarray_crossing(v, inicio, meio, fim):
    soma = 0
    soma_esq = float('-inf')

    for i in range(meio, inicio - 1, -1):
        soma += v[i]
        soma_esq = max(soma_esq, soma)

    soma = 0
    soma_dir = float('-inf')

    for i in range(meio + 1, fim + 1):
        soma += v[i]
        soma_dir = max(soma_dir, soma)

    return soma_esq + soma_dir


def max_subarray(v, inicio, fim):
    if inicio == fim:
        return v[inicio]

    meio = (inicio + fim) // 2

    esq = max_subarray(v, inicio, meio)
    dir = max_subarray(v, meio + 1, fim)
    cruz = max_subarray_crossing(v, inicio, meio, fim)

    return max(esq, dir, cruz)


# Entrada do usuário
entrada = input("Digite os números separados por espaço: ")

vetor = list(map(int, entrada.split()))

resultado = max_subarray(vetor, 0, len(vetor) - 1)

print("Maior soma da subsequência contígua:", resultado)