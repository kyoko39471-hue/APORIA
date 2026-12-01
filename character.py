"""
Create, track, change player's character profile.
"""
from story import LEVEL_UP

START = (0, 0)


# Written by myself
def get_level_stats(level: int) -> dict:
    """
    Return the title, max HP, Clarity for the given level.

    :param level: an integer
    :precondition: level must be between 1 and 3 inclusive
    :postcondition: return the information for the given level
    :return: a dictionary containing the level's title, max HP, and Clarity
    >>> get_level_stats(1)
    {'Title': 'Questioner', 'Max HP': 50, 'Clarity': 0}
    >>> get_level_stats(3)
    {'Title': 'Philosopher', 'Max HP': 150, 'Clarity': 10}
    """
    levels = {
        1: {"Title": "Questioner", "Max HP": 50, "Clarity": 0},
        2: {"Title": "Inquirer", "Max HP": 100, "Clarity": 5},
        3: {"Title": "Philosopher", "Max HP": 150, "Clarity": 10}
    }
    return levels[level]


# Written by myself
def make_character(name: str) -> dict:
    """
    Create a Level 1 character at the start of the board.

    :param name: a string
    :precondition: name is a non-blank string
    :postcondition: the character starts at START with full HP and no items
    :return: a dictionary representing the new character

    >>> character1 = make_character("Maya")
    >>> character1["Name"], character1["Location"], character1["Items"]
    ('Maya', (0, 0), [])
    >>> character1["Level"], character1["Title"], character1["HP"]
    (1, 'Questioner', 50)
    """
    character = {
        "Name": name,
        "Location": START,
        "Items": [],
        "Level": 1
    }
    character.update(get_level_stats(1))
    character["HP"] = character["Max HP"]
    return character


# Written by myself
def is_alive(character: dict) -> bool:
    """
    Determine if the HP is above 0.

    :param character: a dict
    :precondition: character must be a dict created and maintained by APORIA
    :precondition: character must have an integer "HP" value
    :postcondition: determine if the HP is above 0
    :return: True if the HP is above 0, False otherwise

    >>> is_alive({"HP": 1})
    True
    >>> is_alive({"HP": 0})
    False
    """
    return character["HP"] > 0


# Written by myself
def take_damage(character: dict, damage: int) -> None:
    """
    Subtract the damage from HP without going below 0.

    :param character: a dict
    :param damage: a non-negative int
    :precondition: character must be a dict with an integer "HP" value
    :precondition: damage must be a non-negative integer
    :postcondition: reduce the character's HP by damage, but not below 0
    :return: None

    >>> character1 = {"HP": 50}
    >>> take_damage(character1, 10)
    >>> character1["HP"]
    40
    >>> take_damage(character1, 40)
    >>> character1["HP"]
    0
    >>> character1 = {"HP": 5}
    >>> take_damage(character1, 10)
    >>> character1["HP"]
    0
    """
    character["HP"] = max(0, character["HP"] - damage)


def character_has_leveled(character: dict) -> bool:
    """
    Determine if the level-up is due.

    :param character: a dict
    :precondition: character must be produced by this program
    :postcondition: determine if the level-up is due
    :return: a boolean
    >>> character_has_leveled({"Items": ["Sword"], "Level": 1})
    True
    >>> character_has_leveled({"Items": ["Sword"], "Level": 2})
    False
    """

    if len(character["Items"]) == 0:
        return False
    elif 3 > len(character["Items"]) > 0:
        if character["Level"] < 2:
            return True
        return False
    else:
        if character["Level"] < 3:
            return True
        return False


# AI-assisted (Claude): completed my draft with the message and doctests.
def execute_glow_up_protocol(character: dict) -> None:
    """
    Apply the next level to the character when a level-up is due.

    :param character: a dict representing the character's profile
    :precondition: character must be a dict produced by make_character
    :postcondition: if a level-up is due, raise the level, update Title,
                    Max HP and Clarity, and refill HP
    :postcondition: if a level-up is due, show the level-up message
    :return: None

    >>> maya = {"Items": ["Sword"], "Level": 1, "Title": "Questioner",
    ...         "Max HP": 50, "HP": 20, "Clarity": 0}
    >>> execute_glow_up_protocol(maya)
    <BLANKLINE>
    You are now a Level 2 Inquirer!
    Max HP rises to 100. Clarity rises to 5.
    >>> maya["HP"]
    100
    >>> sage = {"Items": ["A", "B", "C", "D", "E", "F"], "Level": 3,
    ...         "Title": "Philosopher", "Max HP": 150, "HP": 1, "Clarity": 10}
    >>> execute_glow_up_protocol(sage)
    >>> sage["Level"], sage["HP"]
    (3, 1)
    """
    if character_has_leveled(character):
        character["Level"] += 1
        stats = get_level_stats(character["Level"])
        character["Title"] = stats["Title"]
        character["Max HP"] = stats["Max HP"]
        character["Clarity"] = stats["Clarity"]
        character["HP"] = character["Max HP"]
        message = LEVEL_UP.format(level=character["Level"],
                                  title=character["Title"],
                                  max_hp=character["Max HP"],
                                  clarity=character["Clarity"])
        print(f"\n{message}")


# AI-assisted (Claude): wrote this function from my description.
def show_status(character: dict) -> None:
    """
    Print the character's status on one line.

    :param character: a dict representing the character's profile
    :precondition: character must be a dict produced by make_character
    :postcondition: print the name, level, title, HP, Clarity and number of
                    items, without changing the character
    :return: None

    >>> maya = {"Name": "Maya", "Level": 2, "Title": "Inquirer", "HP": 80,
    ...         "Max HP": 100, "Clarity": 5, "Items": ["Sword"]}
    >>> show_status(maya)
    Maya | Level 2 Inquirer | HP 80/100 | Clarity 5 | Items 1
    >>> show_status(make_character("Sam"))
    Sam | Level 1 Questioner | HP 50/50 | Clarity 0 | Items 0
    """
    print(f"{character['Name']} | Level {character['Level']} "
          f"{character['Title']} | "
          f"HP {character['HP']}/{character['Max HP']} | "
          f"Clarity {character['Clarity']} | "
          f"Items {len(character['Items'])}")
