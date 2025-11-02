# Imports
import os
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from helper.utils import criar_gif
from helper.graphs import plt_grafico_linha

# Função para calcular a probabilidade de infecção
def probabilidade_infeccao(num_infectados_vizinhos, beta):
    """
    Calcula a probabilidade de infecção com base nos vizinhos infectados.
    """
    return 1 - ( 1 - beta ) ** num_infectados_vizinhos

# Função para simular o modelo SIR
def simular_sir(L, beta, gama, steps, infectados_iniciais=0.01):
    """
    Simula o modelo SIR em uma grade de tamanho LxL.

    Parâmetros:
        L: int - Dimensão da grade (LxL)
        beta: float - Taxa de transmissão
        gama: float - Taxa de recuperação
        steps: int - Número de passos de tempo
        infectados_iniciais: float - Fração inicial de infectados

    Retorna:
        populacao_total: list - Lista com a contagem de estados ao longo do tempo
    """
    inf_inicial = int(infectados_iniciais * L ** 2)

    # Inicialização das populações
    populacao_t0 = np.zeros((L, L), dtype=int)
    populacao_t1 = np.zeros((L, L), dtype=int)
    populacao_total = []

    # Inicializa os infectados iniciais
    for _ in range(inf_inicial):
        i, j = random.randint(0, L - 1), random.randint(0, L - 1)
        populacao_t0[i, j] = 1

    # Configurações para o gráfico
    cmap = ListedColormap(['yellowgreen', 'orangered', 'lightseagreen'])
    os.makedirs('figures', exist_ok=True)
    neighbors_offsets = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # Simulação ao longo dos passos de tempo
    for t in range(steps):
        for i in range(L):
            for j in range(L):
                estado_atual = populacao_t0[i, j]
                if estado_atual == 0:  # Suscetível
                    num_infectados_vizinhos = sum(
                        1 for dx, dy in neighbors_offsets
                        if 0 <= i + dx < L and 0 <= j + dy < L and populacao_t0[i + dx, j + dy] == 1
                    )
                    p_infeccao = probabilidade_infeccao(num_infectados_vizinhos, beta)
                    populacao_t1[i, j] = 1 if np.random.rand() < p_infeccao else 0
                elif estado_atual == 1:  # Infectado
                    populacao_t1[i, j] = 2 if np.random.rand() < gama else 1
                else:  # Removido
                    populacao_t1[i, j] = 2

        # Conta os estados no tempo t
        counts = {
            'Suscetível': np.sum(populacao_t1 == 0),
            'Infectado': np.sum(populacao_t1 == 1),
            'Removido': np.sum(populacao_t1 == 2),
        }
        populacao_total.append(counts)

        # Atualiza a população
        populacao_t0[:, :] = populacao_t1[:, :]

        R0 =  beta/gama

        # Salva o gráfico do estado atual
        plt.imshow(populacao_t0, cmap=cmap, vmin=0, vmax=2)
        cbar = plt.colorbar(ticks=[0, 1, 2])
        cbar.ax.set_yticklabels(['Suscetível', 'Infectado', 'Removido'])
        plt.title(f"Tempo {t}| R0 = {R0:.2f}")
        plt.savefig(f"./figures/output{t}.jpg")
        plt.close()

    return populacao_total

# Configuração dos parâmetros
L = 100  # Dimensão da grade
beta = 0.2  # Taxa de transmissão
gama = 1/14  # Taxa de recuperação
steps = 100  # Número de passos de tempo


R0 =  beta/gama 

# Executa a simulação
pop_list = simular_sir(L, beta, gama, steps)

print(pop_list[0])

# Gera o GIF com os gráficos salvos
criar_gif('./figures', nome_gif='./outputs/sir.gif', duracao=100)

# Converte os resultados para DataFrame e plota os gráficos
df = pd.DataFrame(pop_list)
plt_grafico_linha(
    list(range(len(df))),
    df['Infectado'],
    df['Suscetível'],
    df['Removido'],
    f'Modelo SIR | R0 = {R0}',
    './outputs/sir.jpg'
)
