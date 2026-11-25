"""
Handle player name input, game input, and menu choices.
"""
from story import NAME_PROMPT


# AI-assisted (Claude): drafted the loop that rejects blank names.
# I added the if statement.
def get_name() -> str:
    """
    Ask the player for a non-blank name.

    :postcondition: reject blank names and remove surrounding spaces
    :return: a string representing player's name
    """
    name = ""
    while name == "":
        name = input(f"{NAME_PROMPT} ").strip()
        if name == "":
            print("Name cannot be blank. Please enter your name.")
    return name


# AI-assisted (Claude): drafted the dictionary comprehension.
def number_options(options: list | tuple) -> dict:
    """
    Create a menu for player to choose.

    Number the available choices starting from 1.

    :param options: a list or tuple of available choices
    :precondition: options must be a list or tuple
    :postcondition: generate a dict menu based on choices available
    :postcondition: original param must not be modified
    :return: a dictionary mapping number strings to choices
    >>> number_options(("Sword", "Key"))
    {'1': 'Sword', '2': 'Key'}
    >>> number_options(())
    {}
    """
    return {
        str(number): option
        for number, option in enumerate(options, start=1)
    }


# AI-assisted (Claude): drafted the menu display and input loop.
def get_choice(menu: dict) -> str:
    """
    Display a menu and ask user to return a valid choice.

    :param menu: a dictionary mapping keys to menu descriptions
    :precondition: menu must be a non-empty dict with string key
    :postcondition: repeatedly prompt until a valid choice is entered
    :postcondition: original dict must not be modified
    :return: the selected menu key as a string
    """
    for key, description in menu.items():
        print(f"{key}. {description}")
    choice = input("Your choice: ").strip().upper()
    while choice not in menu:
        print("That is not one of the choices. Try again.")
        choice = input("Your choice: ").strip().upper()
    return choice