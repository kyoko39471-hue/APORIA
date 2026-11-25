"""
Create, track, change player's character information.
"""


# Written by me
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
