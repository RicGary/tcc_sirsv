import matplotlib.pyplot as plt

def distribuicao_probabilidade(beta, n):
    return 1 - (1 - beta) ** n

beta = 0.2

# Dados para o gráfico
x = list(range(10))
y = [distribuicao_probabilidade(beta, z) for z in x]

# Criar o gráfico novamente com legendas laterais menores
plt.figure(figsize=(12, 8))  # Tamanho do gráfico
plt.plot(x, y)
plt.vlines(x, 0, 1, colors='grey', linestyles='dotted')
plt.hlines(y[4], 0, 9, colors='crimson', linestyles='dashed')
plt.xticks(x)
plt.yticks(y, [f'{(p*100):.0f}%' for p in y], fontsize=10)  # Diminuir tamanho das legendas laterais
plt.title(f'Probabilidade de infecção a partir do número de vizinhos com $\\beta$ = {beta}', fontsize=14)
plt.ylabel('Probabilidade de infecção (approx.)', fontsize=12)
plt.xlabel('Número de vizinhos', fontsize=12)
plt.grid(alpha=0.3)
plt.savefig('./outputs/probabilidade_infeccao_legenda_menor.jpeg', dpi=300)  # Alta resolução
plt.show()

# Dados para o gráfico
x = list(range(10))
plt.figure(figsize=(12, 8))  # Configuração para um único gráfico

for i in range(5, 75, 5):
    color = 'lightgrey'
    if i == 20:
        color = 'blue'
    y = [distribuicao_probabilidade(i / 100, z) for z in x]
    plt.plot(x, y, color=color, label=f'β={i/100:.2f}' if i == 20 else "")

# Adicionando elementos visuais
plt.vlines(x, 0, 1, colors='grey', linestyles='dotted')
plt.xticks(x)
plt.title(f'Probabilidade de infecção a partir do número de vizinhos com múltiplos $\\beta$', fontsize=14)
plt.ylabel('Probabilidade de infecção (approx.)', fontsize=12)
plt.xlabel('Número de vizinhos', fontsize=12)
plt.grid(alpha=0.3)

# Legenda apenas para β=0.2
plt.legend(loc='upper left', fontsize=10)
plt.savefig('./outputs/probabilidade_multiplos_beta.jpeg', dpi=300)
plt.show()

