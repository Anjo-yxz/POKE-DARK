from typing import Callable
from src.Pokemon import Pokemon
from .Api import Api
class GetPokemon:
    def __init__(self, api: Api):
        self.__api = api

    def __build(self, dados) -> Pokemon:
        nome = dados.get("name", "")
        tipos = [t["type"]["name"] for t in dados.get("types", [])]
        tipo_str = ", ".join(tipos) if tipos else ""
        hp = None
        for stat in dados.get("stats", []):
            if stat.get("stat", {}).get("name") == "hp":
                hp = stat.get("base_stat")
                break
        if hp is None and dados.get("stats"):
            hp = dados["stats"][0].get("base_stat")
        hp = int(hp) if hp is not None else 0
        id = int(dados.get("id", 0))
        habs = [a["ability"]["name"] for a in dados.get("abilities", [])]
        hab_str = ", ".join(habs) if habs else ""
        pokemon = Pokemon(nome, tipo_str, hp, id, hab_str)
        return pokemon

    def execute(self, pokemon: str) -> Pokemon:
        dados = self.__api.getPokemon(pokemon)
        return self.__build(dados)