def quick_sort(lista):
    _quick_sort_recursivo(lista, 0, len(lista) - 1)

def _quick_sort_recursivo(lista, inicio, fim):
    if inicio < fim:
        pivo_indice = _particao(lista, inicio, fim)
        _quick_sort_recursivo(lista, inicio, pivo_indice - 1)
        _quick_sort_recursivo(lista, pivo_indice + 1, fim)

def _particao(lista, inicio, fim):
    pivo = lista[fim]
    i = inicio - 1
    for j in range(inicio, fim):
        if lista[j] <= pivo:
            i += 1
            lista[i], lista[j] = lista[j], lista[i]
    lista[i + 1], lista[fim] = lista[fim], lista[i + 1]
    return i + 1