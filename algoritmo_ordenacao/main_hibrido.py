import time
import matplotlib.pyplot as plt
import csv
import os

# garante que o diretório atual seja o da pasta do script
diretorio_do_script = os.path.dirname(os.path.abspath(__file__))
os.chdir(diretorio_do_script)


# imports dos arquivos da mesma pasta
from algoritmoHibrido import ordenar_hibrido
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
    print(f"{'Tamanho':<15}{'Algoritmo Híbrido':<25}")
    for n, th in resultados:
        print(f"{n:<15}{th:<25.8f}")


def salvar_tabela_csv(resultados, nome_arquivo="resultados_hibrido.csv"):
    with open(nome_arquivo, mode="w", newline="") as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow(["Tamanho", "Híbrido"])
        for n, ti in resultados:
            writer.writerow([ n,f"{ti:.10f}".replace('.', ',')])

    print(f"Tabela salva em: {nome_arquivo}")


def gerar_grafico(resultados, nome_arquivo="grafico_hibrido.png"):

    tamanhos = [r[0] for r in resultados]
    tempos_hibrido = [r[1] for r in resultados]
    plt.figure(figsize=(8, 5))

    plt.plot(
        tamanhos,
        tempos_hibrido,
        marker='o',
        linestyle='-',
        color='blue',
        label='Algoritmo Híbrido'
    )

    plt.xlabel("Tamanho (n)")
    plt.ylabel("Tempo (segundos)")
    plt.title("Desempenho do Algoritmo Híbrido")
    plt.legend()
    plt.grid(True, linestyle='--', linewidth=0.5)
    plt.savefig(nome_arquivo)
    plt.close()
    print(f"Gráfico salvo em: {os.path.join(os.getcwd(), nome_arquivo)}")


tamanhos = [10, 100, 1000, 10000, 20000]
resultados = []

for n in tamanhos:

    print(f"\nProcessando n = {n}...")
    qtd_vetores = 5
    vetores = gerar_vetores(n, qtd_vetores)
    repeticoes = 5
    tempo_hibrido = medir_tempo(
        ordenar_hibrido,
        vetores,
        repeticoes
    )

    print(f"Híbrido pronto: {tempo_hibrido:.8f}s")

    resultados.append((n, tempo_hibrido))


mostrar_tabela(resultados)
salvar_tabela_csv(resultados)
gerar_grafico(resultados)