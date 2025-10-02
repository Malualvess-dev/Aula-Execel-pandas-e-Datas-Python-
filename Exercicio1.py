import os
os.system("cls")

import pandas as pd
from datetime import date, datetime

# Exercício:
# Crie a String: "Hoje, quinta, aprendi a criar planilhas com o Pandas! Depois vieram
# as datas. Por fim, fizemos calculo com datas"
 
# 1. Peça para o usuário digitar o primeiro nome dele e no final acrescente a data e
# horario. Exemplo: 'edson021020250920.csv" (xlsx)
 
# 2. Cada palavra da string deve ser uma posição no arquivo csv (tire os caracteres
# que não compoe a palavra, como '!', ',', '.')
 
# 3. A partir do aquivo csv gere uma planilha onde em uma linha cada palavra fique em
# uma célula.


#Exercicio 1

def pedirNome() -> None:

    nm_usuario = input("Digite seu primeiro nome: ")
    agora = datetime.now()
    print(f"Nome do usuário: {nm_usuario}{agora}.csv ")

#Exercicio 2

def frase() -> None:    
    Frase = "Hoje, quinta, aprendi a criar planilhas com o Pandas! Depois vieram as datas. Por fim, fizemos calculo com datas"

    Frase = Frase.replace(",", "")
    Frase = Frase.replace(".", "")
    Frase = Frase.replace("!", "")

    print(Frase)
    return Frase

#Exercicio 3 
def criar_planilha(nome_arquivo, frase):
    palavras = frase.split()  # separa em lista de palavras
    df = pd.DataFrame(palavras, columns=["Palavras"])
    
    # salvar CSV
    df.to_csv(nome_arquivo, index=False, encoding="utf-8")
    
    print(f"Planilha criada com sucesso: {nome_arquivo}")
    print(df)



# Execução
arquivo = pedirNome()
frase_limpa = frase()
criar_planilha(arquivo, frase_limpa)