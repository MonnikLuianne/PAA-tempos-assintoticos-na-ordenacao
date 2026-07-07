import time
import matplotlib.pyplot as plt
import csv
import os

from mergeSort import merge_sort
from quickSort import quick_sort
from geradorDeVetores import gerar_vetores


# pasta onde os arquivos serão salvos
PASTA_SAIDA = "algoritmo_ordenacao"
os.makedirs(PASTA_SAIDA, exist_ok=True)


def medir_tempo(algoritmo, vetores, repeticoes=5):
    tempos = []

    for v in vetores:
        for _ in range(repeticoes):
            copia = v.copy()

            inicio = time.perf_counter()
            algoritmo(copia)
            fim = time.perf_counter()

            tempos.append(fim - inicio)

    return sum(tempos) / len(tempos)


def mostrar_tabela(resultados):
    print("\n===== TABELA FINAL =====")
    print(f"{'Tamanho':<10} {'Merge Sort':<20} {'Quick Sort':<20}")

    for n, ti, ts in resultados:
        print(f"{n:<10} {ti:<20.10f} {ts:<20.10f}")


def salvar_tabela_csv(resultados, nome_arquivo="resultados_nlogn.csv"):
    caminho = os.path.join(PASTA_SAIDA, nome_arquivo)

    with open(caminho, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=';')

        writer.writerow(["Tamanho", "Merge Sort", "Quick Sort"])

        for n, ti, ts in resultados:

            merge_txt = format(ti, ".10f").replace('.', ',')
            quick_txt = format(ts, ".10f").replace('.', ',')

            writer.writerow([
                n,
                f"'{merge_txt}",
                f"'{quick_txt}"
            ])

    print(f"Tabela salva em: {caminho}")


def gerar_grafico(resultados, nome_arquivo="grafico_nlogn.png"):
    caminho = os.path.join(PASTA_SAIDA, nome_arquivo)

    tamanhos = [r[0] for r in resultados]
    tempos_merge = [r[1] for r in resultados]
    tempos_quick = [r[2] for r in resultados]

    plt.figure()

    plt.plot(
        tamanhos,
        tempos_merge,
        marker='o',
        label="Merge Sort"
    )

    plt.plot(
        tamanhos,
        tempos_quick,
        marker='s',
        label="Quick Sort"
    )

    plt.xlabel("Tamanho (n)")
    plt.ylabel("Tempo (segundos)")
    plt.title("Comparação: Merge vs Quick")

    plt.legend()
    plt.grid()

    plt.savefig(caminho)
    plt.close()

    print(f"Gráfico salvo em: {caminho}")


# ---------- EXECUÇÃO ----------

tamanhos = [10, 100, 1000, 10000, 20000]
resultados = []

for n in tamanhos:
    print(f"\nProcessando n = {n}...")

    qtd_vetores = 5
    vetores = gerar_vetores(n, qtd_vetores)

    reps = 5

    t_merge = medir_tempo(merge_sort, vetores, reps)
    print("Merge pronto")

    t_quick = medir_tempo(quick_sort, vetores, reps)
    print("Quick pronto")

    resultados.append((n, t_merge, t_quick))


# ---------- SAÍDA FINAL ----------

mostrar_tabela(resultados)
salvar_tabela_csv(resultados)
gerar_grafico(resultados)