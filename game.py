"""
Sijin Yan
A01516314

Run Aporia.
"""
from story import COURTYARD, OPENING


def game() -> None:
    """
    Run the game.

    :postcondition: display the opening and the first room
    """
    print(f"{OPENING}\n\n{COURTYARD}")


def main() -> None:
    """
    Drive the program.
    """
    game()


if __name__ == "__main__":
    main()
