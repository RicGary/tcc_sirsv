from PIL import Image

import os
import re


def criar_gif(caminho_pasta, nome_gif="animacao.gif", duracao=500):
    # Função para extrair o número do nome do arquivo
    def obter_numero(nome_arquivo):
        # Extrai o número usando regex; assume que o número está antes da extensão
        numero = re.search(r'(\d+)', nome_arquivo)
        return int(numero.group(0)) if numero else 0

    # Lista e ordena os arquivos numericamente
    imagens = [
        os.path.join(caminho_pasta, f)
        for f in os.listdir(caminho_pasta)
        if f.endswith(('.png', '.jpg', '.jpeg'))
    ]
    imagens.sort(key=obter_numero)  # Ordena usando o número extraído

    # Carrega as imagens
    frames = [Image.open(imagem) for imagem in imagens]
    
    # Cria o GIF a partir das imagens carregadas
    if frames:
        frames[0].save(
            nome_gif, 
            save_all=True, 
            append_images=frames[1:], 
            duration=duracao, 
            loop=0
        )
        print(f"GIF criado com sucesso: {nome_gif}")
        
        # Apaga todos os arquivos da pasta
        for imagem in imagens:
            os.remove(imagem)
        print(f"Todos os arquivos da pasta {caminho_pasta} foram apagados.")
    else:
        print("Nenhuma imagem encontrada na pasta.")