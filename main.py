import scrapy

# Exercício:
# Buscar:
# Nome, ID, Tamanho e Peso
# Alguns dados estão dentro da página do Pokemon
# Página do Pokémon deve usar o parser "parser_pokemon"

# Dica: Principais CSS Selectors:
# https://www.w3schools.com/cssref/css_selectors.php

class PokeSpider(scrapy.Spider):
  name = 'pokespider'
  start_urls = ['https://pokemondb.net/pokedex/all']

  def parse(self, response):
    linhas = response.css('table#pokedex > tbody > tr')
    for linha in linhas:
      # yield {
      #   "id": linha.css("td:first-child > span::text").get()
      # }
      link = linha.css("td:nth-child(2) > a::attr(href)").get()
      yield response.follow(link, self.parser_pokemon)
    
  def parser_pokemon(self, response):
    peso = response.css('table.vitals-table > tbody > tr:nth-child(5) > td::text')
    yield {"peso": peso.get()}
