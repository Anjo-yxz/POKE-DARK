import requests

class Api:
    def __init__(self):
        self.__baseApi = "https://pokeapi.co/api/v2"

    def __getRequests(self, rota, nome):
        url = self.__baseApi + f"/{rota}/" + nome
        resp = requests.get(url)
        if resp.status_code != 200:
            raise ValueError(f"Erro na requisição {url}: {resp.status_code} - {resp.text}")
        return resp.json()

    def getPokemon(self, pokemon: str):
        return self.__getRequests("pokemon", pokemon)

    def getPokeDex(self, regiao: str):
        return self.__getRequests("pokedex", regiao)

    def getMachine(self, machine: str):
        return self.__getRequests("machine", machine)

    def getLocation(self, location: str):
        return self.__getRequests("location", location)
