import os 
import pandas as pd

#Dados manipulados

dados = {
    "nome":["Edson", "Maria", "Ester", "Joana"],
    "email": ["edson@gmail.com", "maria@gmail.com", "ester@gmail.com", "joana@gmail.com"],
    "cell":["11948372651", "11994884764", "11928374653", "119233423444"],
}

#Cria um dataFrame com os dados
df = pd.DataFrame(dados)

#Salva o DataFrame em uma planilha execel
df.to_excel("planilha.xlsx", index = False)

#Lê a planilha execel e joga em um DataFrame
df_lida = pd.read_excel("planilha.xlsx")

#Exibe conteudo
print(df_lida)