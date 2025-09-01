# ARQUIVO DE LIMPEZA DE DADOS, GERA O ARQUIVO POXEDEX.JSON COM DADOS LIMPOS

import pandas as pd
import json


#Abrindo arquivo json gerado pelo scrapy
with open('pokemons.json', 'r', encoding='utf-8') as file:
    dados = json.load(file)

df_pokemon = pd.DataFrame(dados)
# df_pokemon = df_pokemon[['numero', 'nome', 'altura', 'peso', 'url']]
# df_pokemon = df_pokemon[['efetividade de cada tipo']]
# df_pokemon = df_pokemon[['numero','evolucoes']]

#Convertendo a coluna numero para inteiro e transformando em index
df_pokemon['index'] = df_pokemon['numero'].astype(int)
df_pokemon.set_index('index', inplace=True)

#Ordenando pelo index
df_pokemon = df_pokemon.sort_index()

#Tira limite de colunas na exibição
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.max_colwidth', None)

# Limpando as colunas altura e peso e deixando altura em cm
df_pokemon['peso'] = pd.Series(df_pokemon['peso']).str.split(' ').str[0]
df_pokemon['altura'] = pd.Series(df_pokemon['altura']).str.split('\xa0').str[0]
df_pokemon['altura'] = df_pokemon['altura'].astype(float)
df_pokemon['altura'] = (df_pokemon['altura'] * 100).round(2)
df_pokemon['altura'] = df_pokemon['altura'].astype(str) + ' cm'

# Substituindo evoluções nulas por "Não evolui"
df_pokemon['evolucoes'] = df_pokemon['evolucoes'].apply(
    lambda x: "Não evolui" if isinstance(x, list) and len(x) == 0 else x
)

# print(df_pokemon.loc[133])

#Salvando arquivo json atualizado com dados limpos
dados = df_pokemon.to_dict(orient="records")

with open("pokedex.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, indent=2, ensure_ascii=False)
