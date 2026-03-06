import sys
from src.Pokemon import Pokemon
from src.Api import Api
from src.GetPokemon import GetPokemon
from src.ExibirPokemon import ExibirPokemon
from src.Menu import Menu
from colorama import Fore, Style


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    Menu() 
    api = Api()
    getter = GetPokemon(api)
    viewer = ExibirPokemon()

    while True:
        print()
        print(Fore.CYAN + "======= POKE DARK =======" + Style.RESET_ALL)
        print("1 - Buscar Pokémon")
        print("2 - Ver Pokédex por região")
        print("3 - Sair")
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            termo = input("Nome ou ID do Pokémon: ").strip().lower()
            if not termo:
                print(Fore.YELLOW + "Entrada vazia, tente novamente." + Style.RESET_ALL)
                continue
            try:
                poke = getter.execute(termo)
                viewer.execute(poke)
            except Exception as e:
                print(Fore.RED + f"Erro ao buscar Pokémon: {e}" + Style.RESET_ALL)
        elif escolha == "2":
            reg = input("Nome da região (ex: kanto, johto): ").strip().lower()
            if not reg:
                print(Fore.YELLOW + "Entrada vazia, tente novamente." + Style.RESET_ALL)
                continue
            try:
                data = api.getPokeDex(reg)
                entries = data.get("pokemon_entries", [])
                print(Fore.GREEN + f"Região {reg} possui {len(entries)} pokémon:" + Style.RESET_ALL)
                for i, entry in enumerate(entries, start=1):
                    name = entry.get("pokemon_species", {}).get("name")
                    print(f"{i:3d}. {name}")
            except Exception as e:
                print(Fore.RED + f"Erro ao buscar Pokédex: {e}" + Style.RESET_ALL)
        elif escolha == "3":
            print(Fore.CYAN + "Saindo... até logo!" + Style.RESET_ALL)
            break
        else:
            print(Fore.YELLOW + "Opção inválida, tente novamente." + Style.RESET_ALL)


if __name__ == "__main__":
    main()
