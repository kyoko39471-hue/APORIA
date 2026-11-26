"""
Run challenges and Stray Doubts, and check for a win.
"""

from menu import get_choice, number_options
from character import is_alive, take_damage


# AI-assisted (Claude): complete code based on docstrings provided
def play_round(character: dict, challenge_round: dict, damage: int) -> None:
    """
    Ask challenge question until the player answers correctly or HP becomes 0.

    :param character: a dict representing the current profile of player
    :param challenge_round: a dict with challenge_round information
    :param damage: an int representing the damage to player
    :precondition: character and challenge must be dicts produced by APORIA
    :postcondition: ask until the answer is right or HP is 0
    :postcondition: each wrong answer shows hint and costs damage minus Clarity
    :return: None
    """
    options = challenge_round["Options"]
    if not options:
        options = character["Items"]
    menu = number_options(options)
    solved = False
    while is_alive(character) and not solved:
        print(f"\n{challenge_round['Question']}")
        solved = get_choice(menu) == challenge_round["Answer"]
        if solved:
            print(challenge_round["Success"])
        else:
            print(f"The second arrow lands. Hint: {challenge_round['Hint']}")
            take_damage(character, damage - character["Clarity"])
