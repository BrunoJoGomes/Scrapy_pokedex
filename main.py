# ARQUIVO QUE FAZ SCRAPING DOS DADOS, GERA O ARQUIVO POKEMONS.JSON

import scrapy


class PokeSpider(scrapy.Spider):
    name = 'pokespider'
    start_urls = ['https://pokemondb.net/pokedex/all']

    def parse(self, response):
        linhas = response.css('table#pokedex > tbody > tr')
        print("\n\n\n\n")
        print((len(linhas)))
        print("\n\n\n\n")
        for linha in linhas:
            pokemon = {
                "numero": linha.css("td:first-child > span::text").get(),
                "url": response.urljoin(linha.css("td:nth-child(2) > a::attr(href)").get()),
                "nome": linha.css("td:nth-child(2) > a::text").get(),
                "tipo": linha.css("td:nth-child(3) > a::text").getall(),
            }
            link = pokemon["url"]
            yield response.follow(link,
                                  self.parser_pokemon,
                                  meta={"pokemon": pokemon})

    def parser_pokemon(self, response):
        nome_pokemon = response.css("h1::text").get()
        
        pokemon = response.meta["pokemon"]
        altura = response.css(
            'table.vitals-table > tbody > tr:nth-child(4) > td::text').get()
        pokemon["altura"] = altura
        peso = response.css(
            'table.vitals-table > tbody > tr:nth-child(5) > td::text').get()
        pokemon["peso"] = peso

        evolucoes = response.css("div.infocard-list-evo div.infocard")
        # niveis = response.css(
        #     "div.infocard-list-evo > span.infocard-arrow > small ::text"
        # ).getall()

        # niveis = response.css("div.infocard-list-evo > span.infocard-arrow > small").xpath("string()").getall()

        infoEvolucoes = []
        for evolucao in evolucoes:
            infoEvolucoes.append({
                "numero":
                evolucao.css(
                    "div.infocard > span.infocard-lg-data >              small::text"
                ).get(),
                "nome":
                evolucao.css(
                    "div.infocard > span.infocard-lg-data > a::text").get(),
                "url":
                response.urljoin(evolucao.css(
                    "div.infocard > span.infocard-lg-data > a::attr(href)").
                get()),
                "item":
                evolucao.css(
                    "div.infocard > span.infocard-lg-data > small > a::text").
                getall(),
                "nivel": evolucao.xpath("preceding-sibling::*[contains(concat(' ', normalize-space(@class), ' '), ' infocard-arrow ')][1]//small").xpath("string()").get(default="Não possui nível")
            })

        pokemon["evolucoes"] = infoEvolucoes

        tipos = response.css(
            "div.resp-scroll.text-center > table.type-table.type-table-pokedex th a::attr(title)"
        ).getall()
        efetividades = response.css(
            "div.resp-scroll.text-center > table.type-table.type-table-pokedex td::attr(title)"
        ).getall()

        efetividade_tipos = {}
        for i, tipo in enumerate(tipos):
            efetividade_tipos[tipo] = efetividades[i]

        pokemon["efetividade de cada tipo"] = efetividade_tipos

        # habilidades_links = response.css(
        #     "table.vitals-table > tbody > tr:nth-child(6) > td > .text-muted a::attr(href)"
        # ).getall()

        habilidades = {}
        habilidades_nome = response.css(
            "table.vitals-table > tbody > tr:nth-child(6) > td > .text-muted a::text"
        ).getall()
        habilidades_desc = response.css(
            "table.vitals-table > tbody > tr:nth-child(6) > td > .text-muted a::attr(title)"
        ).getall()

        habilidades_link = response.css(
            "table.vitals-table > tbody > tr:nth-child(6) > td > .text-muted a::attr(href)"
        ).getall()

        habilidades_link = [response.urljoin(link) for link in habilidades_link]
        # pokemon["habilidades"] = []

        for i, habilidade in enumerate(habilidades_nome):
            # yield response.follow(link,
            #                       self.parser_pokemon_habilidade,
            #                       meta={"pokemon": pokemon, "total_habilidades": len(habilidades_links)})
            habilidades[habilidade] = [habilidades_desc[i], habilidades_link[i]]
            # habilidades["url"] = habilidades_link[i]

        pokemon["habilidades"] = habilidades
        yield pokemon

    # def parser_pokemon_habilidade(self, response):
    #   pokemon = response.meta["pokemon"]
    #   total_habilidades = response.meta["total_habilidades"]

    #   habilidade = {
    #       "nome": response.css("h1::text").get(),
    #       "efeito": ""
    #   }
    #   efeito_desc = response.css("p ::text").getall()
    #   habilidade["efeito"] = "".join(efeito_desc)

    #   pokemon["habilidades"].append(habilidade)

    #   if len(pokemon["habilidades"]) == total_habilidades:
    #       yield pokemon
