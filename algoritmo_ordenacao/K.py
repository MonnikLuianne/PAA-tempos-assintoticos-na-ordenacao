import time
import random
import os
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter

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
    # Pivô aleatório
    indice_pivo = random.randint(inicio, fim)
    lista[indice_pivo], lista[fim] = lista[fim], lista[indice_pivo]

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

    fim = time.perf_counter()

    return fim - inicio


def testar(tamanhos, repeticoes=100):
    tempos_i = []
    tempos_q = []

    for n in tamanhos:
        ti = 0
        tq = 0

        for _ in range(repeticoes):

            # Gera vetor novo a cada repetição
            vetor = [random.randint(0, 10000) for _ in range(n)]

            ti += medir(insertion_sort, vetor)
            tq += medir(quick_sort, vetor)

        tempos_i.append(ti / repeticoes)
        tempos_q.append(tq / repeticoes)

    return tempos_i, tempos_q


# Intervalo de tamanhos
tamanhos1 = list(range(10, 501, 10))

# Executa testes
tempos_i1, tempos_q1 = testar(tamanhos1)

# Busca aproximada do ponto k
k_aprox = None
janela_confirmacao = 3
contagem_vitorias = 0

for i in range(len(tamanhos1)):

    if tempos_q1[i] < tempos_i1[i]:
        contagem_vitorias += 1

        if contagem_vitorias == janela_confirmacao:
            k_aprox = tamanhos1[i - (janela_confirmacao - 1)]
            break

    else:
        contagem_vitorias = 0


# Criação do gráfico
plt.figure(figsize=(10, 6))

plt.plot(
    tamanhos1,
    tempos_i1,
    marker='o',
    label="Insertion Sort",
    linewidth=2
)

plt.plot(
    tamanhos1,
    tempos_q1,
    marker='s',
    label="Quick Sort",
    linewidth=2
)

# Linha do ponto k
if k_aprox:

    plt.axvline(
        x=k_aprox,
        color='red',
        linestyle='--',
        label=f'Ponto de Corte (k={k_aprox})'
    )

    plt.annotate(
        f'K ≈ {k_aprox}',
        xy=(k_aprox, tempos_q1[tamanhos1.index(k_aprox)]),
        xytext=(
            k_aprox + 20,
            tempos_q1[tamanhos1.index(k_aprox)] * 1.5
        ),
        arrowprops=dict(
            facecolor='black',
            shrink=0.05,
            width=1
        )
    )

# Formatação
plt.gca().yaxis.set_major_formatter(
    FormatStrFormatter('%.6f')
)

plt.title("Análise do ponto k: Insertion Sort vs Quick Sort")
plt.xlabel("Tamanho da entrada (n)")
plt.ylabel("Tempo médio (segundos)")

plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

# Salvar no diretório do script
diretorio_atual = os.path.dirname(os.path.abspath(__file__))

caminho_arquivo = os.path.join(
    diretorio_atual,
    "grafico_ponto_k.png"
)

plt.savefig(
    caminho_arquivo,
    dpi=300,
    bbox_inches='tight'
)

print(f"\nGráfico salvo com sucesso em:\n{caminho_arquivo}")

# Mostrar gráfico
plt.show()

# Resultado final
if k_aprox:
    print(f"\nK aproximado ≈ {k_aprox}")

else:
    print("\nNão foi possível identificar o k claramente.")