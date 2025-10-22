import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

dados = pd.read_csv("games.csv")

# print("Printar as Colunas do DataFrame")
# print(dados.columns)
# print("===============================")
# print("Printar as 5 primeiras linhas do DataFrame")
# print(dados.head(5))
# print("===============================")
# print("Printar as informações do DataFrame")
# print(dados.info)

#remover linhas sem gênero
dados = dados.dropna(subset=["Genres"])

#Separar gêneros (baseado quando tem mais um por jogo)
dados["Genres"] = dados["Genres"].str.split(",")
dados_separar = dados.explode("Genres") #fução explode  é usada para transformar elementos de uma lista em linhas separadas em um DataFrame, replicando os valores das outras colunas para cada nova linha
dados_separar["Genres"] = dados_separar["Genres"].str.strip()

#Calcular média de vendas por gênero

vendas_generos = dados_separar.groupby("Genres")["Estimated owners"].mean().reset_index()

#selecionar os 10 gêneros mais vendidos
top_generos = vendas_generos.sort_values(by="Estimated owners", ascending=False).head(10)

plt.figure(figsize=(10,6))
plt.barh(top_generos["Genres"], top_generos["Estimated owners"], color="skyblue")
plt.xlabel("Vendas Estimadas (média)")
plt.ylabel("Gênero")
plt.title("Top 10 Gêneros de Jogos Mais Vendidos na Steam")
plt.tight_layout()
plt.gca().invert_yaxis()
#plt.gca().para obter a instância dos eixos (Axes) atuais do gráfico
plt.show()

#projeção de crescimento de 5 meses

fator_crescimento = (1.1) ** 5 #calculo para crescimento de 5 meses
top_generos["Projeção (5 meses)"] = top_generos["Estimated owners"] * fator_crescimento


#Grafico de crescimento por gênero 

plt.figure(figsize=(10,6))
largura_barra = 0.35
posicoes = np.arange(len(top_generos))

plt.bar(posicoes - largura_barra/2, top_generos['Estimated owners'], 
        width=largura_barra, label='Atuais', color='skyblue')
plt.bar(posicoes + largura_barra/2, top_generos['Projeção (5 meses)'], 
        width=largura_barra, label='Projeção', color='lightgreen')

plt.xticks(posicoes, top_generos['Genres'], rotation=45, ha='right')
plt.xlabel('Gênero de Jogo')
plt.ylabel('Vendas Estimadas (média)')
plt.title('Projeção de Crescimento por Gênero (5 Meses)')
plt.legend()
plt.tight_layout()
plt.show()