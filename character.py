"""
Create, track, change player's character profile.
"""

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
    character = {"Name": name, "Location": START, "Items": [], "Level": 1}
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

