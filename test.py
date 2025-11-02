import matplotlib.pyplot as plt
import numpy as np

def eq_novos_infectados(suscetiveis, infectados, beta, N):
    return beta * infectados * suscetiveis / N 

def eq_removidos(infectados, gama):
    return gama * infectados

# Ajuste dos parâmetros
beta_values = np.linspace(0.05, 0.5, 100)  # Intervalo de beta ajustado
gamma = np.linspace(1/30, 1/2, 100)  # Período infeccioso médio de 10 dias

s1 = 9000
i1 = 1000
r1 = 0

N = s1 + i1 + r1

# Parâmetros de tempo
delta_t = 0.1
tempo_total = 160
passos_tempo = int(tempo_total / delta_t)
tempo = [i * delta_t for i in range(passos_tempo)]
for gama in gamma: 

    # Listas para armazenar os resultados da simulação
    final_recovered_fraction = []

    for beta in beta_values:
        suscetiveis = [s1]
        infectados = [i1]
        recuperados = [r1]

        for t in range(passos_tempo):
            novos_infectados = eq_novos_infectados(suscetiveis[t], infectados[t], beta, N) * delta_t
            novos_removidos = eq_removidos(infectados[t], gama) * delta_t

            # Garantir que não exceda os limites
            novos_infectados = min(novos_infectados, suscetiveis[t])
            novos_removidos = min(novos_removidos, infectados[t])

            # Atualização das populações
            suscetiveis.append(suscetiveis[t] - novos_infectados)
            infectados.append(infectados[t] + novos_infectados - novos_removidos)
            recuperados.append(recuperados[t] + novos_removidos)

        # Fração final de recuperados
        final_recovered_fraction.append(recuperados[-1] / N)

    R0_values = beta_values / gama

    # Calcular o limite teórico de imunidade de rebanho
    herd_immunity_threshold = 1 - (1 / R0_values)

    # Converter listas em arrays numpy para facilitar a filtragem
    R0_values = np.array(R0_values)
    herd_immunity_threshold = np.array(herd_immunity_threshold)
    final_recovered_fraction = np.array(final_recovered_fraction)

    # Filtrar valores de R0 > 1
    mask = R0_values > 1
    R0_values_filtered = R0_values[mask]
    herd_immunity_threshold_filtered = herd_immunity_threshold[mask] * 100

    # Plotagem dos resultados
    plt.figure(figsize=(10, 6))
    plt.plot(R0_values_filtered, herd_immunity_threshold_filtered, label='Limite Teórico (Imunidade de Rebanho)')
    # plt.plot(R0_values_filtered, final_recovered_fraction_filtered, label='Fração Final Recuperada')
    plt.xlabel('$R_0$')
    plt.ylabel('Porcentagem da População (%)')
    plt.title('Imunidade de Rebanho vs. $R_0$ no Modelo SIR')
    plt.legend()

    # Grid e exibição
    plt.grid(True)
plt.show()