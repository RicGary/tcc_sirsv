import matplotlib.pyplot as plt

def plt_grafico_linha(tempo, infectados, suscetiveis, recuperados, titulo, path):
    
    plt.plot(tempo, suscetiveis, color='yellowgreen', label='suscetiveis')
    plt.plot(tempo, infectados, color='orangered', label='infectados')
    plt.plot(tempo, recuperados, color='lightseagreen', label='recuperados')

    plt.legend()
    plt.title(titulo)
    plt.xlabel('Tempo (dias)')
    plt.ylabel('Pessoas')

    plt.savefig(path)

