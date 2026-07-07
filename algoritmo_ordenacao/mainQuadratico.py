import time
import matplotlib.pyplot as plt
import csv
import os

from insertionSort import insertion_sort
from selectionSort import selection_sort
from geradorDeVetores import gerar_vetores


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
    print(f"{'Tamanho':<10} {'Insertion Sort':<20} {'Selection Sort':<20}")

    for n, ti, ts in resultados:
        print(f"{n:<10} {ti:<20.6f} {ts:<20.6f}")


def salvar_tabela_csv(resultados, nome_arquivo="resultados_quadratico.csv"):
    with open(nome_arquivo, mode="w", newline="") as f:
        writer = csv.writer(f, delimiter=';')  # separador correto pro Excel BR

        writer.writerow(["Tamanho", "Insertion Sort", "Selection Sort"])

        for n, ti, ts in resultados:
            writer.writerow([
                n,
                f"{ti:.6f}".replace('.', ','),  # converte pra padrão BR
                f"{ts:.6f}".replace('.', ',')
            ])

    print(f"Tabela salva em: {nome_arquivo}")


def gerar_grafico(resultados, nome_arquivo="grafico_quadratico.png"):
    tamanhos = [r[0] for r in resultados]
    tempos_insertion = [r[1] for r in resultados]
    tempos_selection = [r[2] for r in resultados]

    plt.figure()
    plt.plot(tamanhos, tempos_insertion, marker='o', label="Insertion Sort")
    plt.plot(tamanhos, tempos_selection, marker='s', label="Selection Sort")

    plt.xlabel("Tamanho (n)")
    plt.ylabel("Tempo (segundos)")
    plt.title("Comparação: Insertion vs Selection")

    plt.legend()
    plt.grid()

    plt.savefig(nome_arquivo)
    plt.close()

    print(f"Gráfico salvo em: {nome_arquivo}")


# ---------------- EXECUÇÃO ----------------

print("Diretório atual:", os.getcwd())

tamanhos = [10, 100, 1000, 10000, 20000]

resultados = []

for n in tamanhos:
    print(f"\nProcessando n = {n}...")

    # menos vetores no caso grande
    qtd_vetores = 5 #if n < 20000 else 2
    vetores = gerar_vetores(n, qtd_vetores)

    # menos repetições no caso grande
    reps = 5  #if n < 20000 else 1

    t_insertion = medir_tempo(insertion_sort, vetores, reps)
    print("Insertion pronto")

    t_selection = medir_tempo(selection_sort, vetores, reps)
    print("Selection pronto")

    resultados.append((n, t_insertion, t_selection))


# ---------- SAÍDA FINAL ----------

mostrar_tabela(resultados)
salvar_tabela_csv(resultados)
gerar_grafico(resultados)