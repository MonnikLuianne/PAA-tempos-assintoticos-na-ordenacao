import time
import random
import os
import matplotlib.pyplot as plt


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


def medir(func, v):
    copia = v.copy()

    inicio = time.perf_counter()

    func(copia)

    return time.perf_counter() - inicio


def testar(tamanhos, repeticoes=30):
    tempos_i = []
    tempos_q = []

    for n in tamanhos:
        ti = 0
        tq = 0

        for _ in range(repeticoes):
            vetor = [random.randint(0, 10000) for _ in range(n)]

            ti += medir(insertion_sort, vetor)
            tq += medir(quick_sort, vetor)

        tempos_i.append(ti / repeticoes)
        tempos_q.append(tq / repeticoes)

    return tempos_i, tempos_q


# tamanhos testados
tamanhos1 = list(range(0, 1001, 100))

# executa os testes
tempos_i1, tempos_q1 = testar(tamanhos1)

# encontra aproximação do k
k_aprox = None

for i in range(len(tamanhos1)):
    if tempos_q1[i] < tempos_i1[i]:
        k_aprox = tamanhos1[i]
        break


# cria gráfico
plt.figure(figsize=(12, 5))

plt.plot(
    tamanhos1,
    tempos_i1,
    marker='o',
    label="Insertion Sort"
)

plt.plot(
    tamanhos1,
    tempos_q1,
    marker='s',
    label="Quick Sort"
)

# linha do k
if k_aprox is not None:
    plt.axvline(
        x=k_aprox,
        color='red',
        linestyle='--',
        label=f'k ≈ {k_aprox}'
    )

# configuração visual
plt.xticks(tamanhos1)

plt.title("Busca do ponto k")
plt.xlabel("Tamanho da entrada (n)")
plt.ylabel("Tempo médio (segundos)")

plt.legend()
plt.grid()
plt.tight_layout()

# salva no mesmo diretório do script
diretorio_atual = os.path.dirname(
    os.path.abspath(__file__)
)

caminho_arquivo = os.path.join(
    diretorio_atual,
    "grafico_k.png"
)

plt.savefig(
    caminho_arquivo,
    dpi=300,
    bbox_inches='tight'
)

print(f"\nGráfico salvo em:\n{caminho_arquivo}")

# mostra o gráfico
plt.show()

# mostra o k encontrado
if k_aprox is not None:
    print(f"\nK aproximado ≈ {k_aprox}")

else:
    print("\nNão foi possível identificar o k.")