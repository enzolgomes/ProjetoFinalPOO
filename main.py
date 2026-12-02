from cinema import Cinema
from menu import Menu


def main() -> None:
    cinema = Cinema("CinePOO")
    menu = Menu(cinema)
    try:
        menu.executar()
    except (KeyboardInterrupt, EOFError):
        print("\nEncerrando o sistema. Até logo!")


if __name__ == "__main__":
    main()
