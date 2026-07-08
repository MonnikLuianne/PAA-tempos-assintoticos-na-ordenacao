import matplotlib.pyplot as plt
import pandas as pd

from gerar_cidades import gerar_cidades
from tsp_forca_bruta import tsp_forca_bruta
from tsp_vizinho_proximo import tsp_vizinho_proximo


def executar_experimentos():
    tamanhos = [4, 6, 8, 10, 15, 30, 50, 100, 200]
    dados_experimento = []

    print("\n" + "=" * 60)
    print(" INICIANDO OS EXPERIMENTOS DO CAIXEIRO VIAJANTE (TSP) ")
    print("=" * 60)

    for n in tamanhos:
        print(f"Processando cenário com N = {n} cidades...")

        cidades = gerar_cidades(n)
        res_vp = tsp_vizinho_proximo(cidades)

        if n <= 10:
            res_fb = tsp_forca_bruta(cidades)
            dist_fb = round(res_fb["distancia"], 2)
            tempo_fb = res_fb["tempo"]
            proximidade = f"{round((res_fb['distancia'] / res_vp['distancia']) * 100, 2)}%"
        else:
            dist_fb = "N/A (Intratável)"
            tempo_fb = None
            proximidade = "N/A"

        dados_experimento.append(
            {
                "Nº Cidades": n,
                "Tempo FB (s)": (
                    f"{tempo_fb:.6f}" if tempo_fb is not None else "N/A"
                ),
                "Tempo VP (s)": f"{res_vp['tempo']:.6f}",
                "Distância FB": dist_fb,
                "Distância VP": round(res_vp["distancia"], 2),
                "Precisão VP (%)": proximidade,
                "_tempo_fb_float": tempo_fb,
                "_tempo_vp_float": res_vp["tempo"],
            }
        )

    df = pd.DataFrame(dados_experimento)
    colunas_exibicao = [
        "Nº Cidades",
        "Tempo FB (s)",
        "Tempo VP (s)",
        "Distância FB",
        "Distância VP",
        "Precisão VP (%)",
    ]

    print("\n Salvando a tabela como imagem no diretório...")

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.axis("off")

    tabela_grafica = ax.table(
        cellText=df[colunas_exibicao].values,
        colLabels=colunas_exibicao,
        cellLoc="center",
        loc="center",
    )

    tabela_grafica.auto_set_font_size(False)
    tabela_grafica.set_fontsize(11)
    tabela_grafica.scale(1.2, 1.8)

    for (linha, coluna), celula in tabela_grafica.get_celld().items():
        if linha == 0:  # Cabeçalho
            celula.set_text_props(weight="bold", color="white")
            celula.set_facecolor("#1976D2")
        else:  # Linhas de dados
            if linha % 2 == 0:
                celula.set_facecolor("#F2F2F2")
            else:
                celula.set_facecolor("white")

    plt.tight_layout()
    plt.savefig("tabela_resultados.png", dpi=300, bbox_inches="tight")
    plt.close()
    print(" Tabela salva com sucesso como 'tabela_resultados.png'")

    print("\n Renderizando gráficos com visual científico...")
    plt.style.use("seaborn-v0_8-whitegrid")

    plt.figure(figsize=(10, 5))
    df_fb = df[df["_tempo_fb_float"].notna()]

    plt.plot(
        df_fb["Nº Cidades"],
        df_fb["_tempo_fb_float"],
        marker="o",
        markersize=6,
        linewidth=2,
        color="#D32F2F",
        label="Força Bruta (Exato - $O(N!)$)",
    )
    plt.plot(
        df["Nº Cidades"],
        df["_tempo_vp_float"],
        marker="s",
        markersize=6,
        linewidth=2,
        color="#1976D2",
        label="Vizinho Mais Próximo (Heurística - $O(N^2)$)",
    )

    plt.yscale("log")
    plt.title(
        "Análise de Complexidade de Tempo: Força Bruta vs Heurística",
        fontsize=13,
        fontweight="bold",
        pad=15,
    )
    plt.xlabel("Quantidade de Cidades (N)", fontsize=11)
    plt.ylabel("Tempo de Execução (Segundos) - Escala Log", fontsize=11)
    plt.legend(frameon=True, facecolor="white", edgecolor="none", fontsize=10)
    plt.tight_layout()
    plt.savefig("grafico_tempo_tsp.png", dpi=300)
    plt.close()

    plt.figure(figsize=(10, 5))
    df_pequeno = df[df["_tempo_fb_float"].notna()]

    x = df_pequeno["Nº Cidades"]
    largura = 0.35

    plt.bar(
        x - largura / 2,
        df_pequeno["Distância FB"].astype(float),
        largura,
        label="Força Bruta (Caminho Ótimo)",
        color="#8B0000",
        edgecolor="black",
        alpha=0.9,
    )
    plt.bar(
        x + largura / 2,
        df_pequeno["Distância VP"].astype(float),
        largura,
        label="Vizinho Mais Próximo (Aproximado)",
        color="#4682B4",
        edgecolor="black",
        alpha=0.9,
    )

    plt.title(
        "Qualidade da Solução: Comparativo da Distância Total",
        fontsize=13,
        fontweight="bold",
        pad=15,
    )
    plt.xlabel("Quantidade de Cidades (N)", fontsize=11)
    plt.ylabel("Distância Total Acumulada", fontsize=11)
    plt.xticks(x)
    plt.legend(frameon=True, facecolor="white", edgecolor="none", fontsize=10)
    plt.tight_layout()
    plt.savefig("grafico_distancia_tsp.png", dpi=300)
    plt.close()

    print(" Experimentos concluídos!")
    print(
        " Todos os 3 arquivos de imagem (.png) estão prontos na sua pasta!"
    )


if __name__ == "__main__":
    executar_experimentos()