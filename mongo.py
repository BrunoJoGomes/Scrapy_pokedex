# ARQUIVO DE CRIAÇÃO DO BANCO, CRIA A COLEÇÃO POKEMONS E FAZ AS QUERIES

import json 
from pymongo import MongoClient
import re

client = MongoClient("mongodb+srv://pokedex:pokedex@cluster0.g7vfuoa.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

db = client["pokedex_db"]
colecao = db["pokemons"]

with open('pokedex.json', 'r', encoding='utf-8') as file:
  dados = json.load(file)

# colecao.insert_many(dados)

# QUERIES
# Quantos Pokemons são de 2 tipos ou mais?
print("\nQuantos pokémons são de dois tipos ou mais?\n")

match = {"$expr": {"$gte": [{"$size": "$tipo"}, 2]}}
pokemons_resultado = list(db.pokemons.find(match))
print("Resposta:", len(pokemons_resultado))
for pokemon in pokemons_resultado:
   print(f'{pokemon["numero"]}: {pokemon["nome"]} - {pokemon["tipo"]}')

# Quais Pokemons do tipo água são evoluções que ocorrem depois do Level 30?
print("\nQuais pokémons do tipo água são evoluções que ocorrem depois do nível 30?\n")
match = {
  "evolucoes.item": "Water"
}

print("Resposta:\n")
evolucoes_vistas = set()

for pokemon in db.pokemons.find(match):
    for evolucao in pokemon.get("evolucoes", []):
        nivel_str = evolucao.get("nivel", "")
        tipos = evolucao.get("item", [])

        if not nivel_str or "Não possui nível" in nivel_str:
            continue

        if "Water" in tipos:
            nivel_match = re.search(r"\d+", nivel_str)
            if nivel_match:
                nivel = int(nivel_match.group())
                if nivel > 30:
                    chave = (evolucao["nome"], tuple(tipos), nivel_str)
                    if chave not in evolucoes_vistas:
                        evolucoes_vistas.add(chave)
                        print(f'{evolucao["nome"]} - {tipos} - {nivel_str}')