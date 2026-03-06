from colorama import Fore, Style


class ExibirPokemon:
    def __init__(self):
        pass

    def execute(self, pokemon):
        if pokemon is None:
            print(Fore.RED + "Nenhum Pokémon para exibir." + Style.RESET_ALL)
            return

        try:
            print(Fore.GREEN + str(pokemon) + Style.RESET_ALL)
        except Exception:
            print(Fore.YELLOW + "--- Dados do Pokémon ---" + Style.RESET_ALL)
            for attr in ["nome", "tipo", "hp", "id", "habilidade"]:
                if hasattr(pokemon, attr):
                    val = getattr(pokemon, attr)
                    print(f"{attr.capitalize()}: {val}")
            print(Style.RESET_ALL)

