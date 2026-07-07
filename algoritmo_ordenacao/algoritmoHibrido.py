
def insertion_sort(v):
    for i in range(1, len(v)):
        chave = v[i]
        j = i - 1
        while j >= 0 and v[j] > chave:
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = chave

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


K = 50
def algoritmo_hibrido(lista, inicio, fim):
    tamanho_subvetor = fim - inicio + 1

    if inicio >= fim:
        return

    if tamanho_subvetor <= K:
        subvetor = lista[inicio:fim + 1]
        insertion_sort(subvetor)
        lista[inicio:fim + 1] = subvetor

    else:
        pivo_indice = _particao(lista, inicio, fim)
        algoritmo_hibrido(lista,inicio,pivo_indice - 1)
        algoritmo_hibrido(lista,pivo_indice + 1,fim)


def ordenar_hibrido(lista):
    algoritmo_hibrido(lista,0,len(lista) - 1)