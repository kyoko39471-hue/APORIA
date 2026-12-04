"""
Run challenges and Stray Doubts, and check for a win.
"""
import random

from menu import get_choice, number_options
from character import is_alive, take_damage
from story import REWARD

DOUBT_CHANCE = 0.25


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


# AI-assisted (Claude): complete code based on docstrings provided
def execute_challenge(character: dict, challenge: dict) -> None:
    """
    Show the intro, apply the first arrow, then play each round while alive.

    :param character: a dict representing character's profile
    :param challenge: a dict representing a challenge
    :precondition: character and challenge must be dict produced by APORIA
    :postcondition: show the intro, apply the effect, ask players to play
    :return: None

    >>> character1 = {"HP": 10, "Clarity": 0, "Items": []}
    >>> challenge1 = {"Intro": "A monster appears.", "Damage": 10,
    ...               "Rounds": [{"Question": "Unused"}]}
    >>> execute_challenge(character1, challenge1)
    <BLANKLINE>
    A monster appears.
    >>> character1["HP"]
    0
    """
    print(f"\n{challenge['Intro']}")
    take_damage(character, challenge["Damage"])
    for challenge_round in challenge["Rounds"]:
        if is_alive(character):
            play_round(character, challenge_round, challenge["Damage"])


# Written by myself, reviewed by AI (Claude)
def collect_reward(character: dict, challenge: dict) -> None:
    """
    Add the item, restore HP, show reward text.

    :param character: a dict representing character's profile
    :param challenge: a dict representing a challenge
    :precondition: character and challenge must be dict produced by APORIA
    :postcondition: add item to character's items, restore HP to Max HP
    :return: None

    >>> maya = {"Items": [], "HP": 20, "Max HP": 50}
    >>> collect_reward(maya, {"Reward": "Sword", "Inscription": "Sharp."})
    <BLANKLINE>
    You found: Sword
    Sharp.
    >>> maya["Items"]
    ['Sword']
    >>> maya["HP"]
    50
    >>> collect_reward(maya, {"Reward": "Key", "Inscription": "Opens."})
    <BLANKLINE>
    You found: Key
    Opens.
    >>> maya["Items"]
    ['Sword', 'Key']
    """
    character["Items"].append(challenge["Reward"])
    character["HP"] = character["Max HP"]
    reward = REWARD.format(reward=challenge["Reward"],
                           inscription=challenge["Inscription"])
    print(f"\n{reward}")


# AI-assisted (Claude): wrote this function and its docstring.
def meet_obstacle(character: dict, challenge: dict, doubts: dict) -> None:
    """
    Run what waits on the character's new square.

    :param character: a dict representing the character's profile
    :param challenge: the current challenge dict
    :param doubts: a dict from make_doubts, keyed by level
    :precondition: character, challenge and doubts must come from this program
    :postcondition: in the challenge's room, run the challenge and, if the
                    character survives, collect the reward
    :postcondition: anywhere else, run a random doubt for the character's
                    level DOUBT_CHANCE of the time, otherwise do nothing
    :return: None
    """
    if character["Location"] == challenge["Location"]:
        execute_challenge(character, challenge)
        if is_alive(character):
            collect_reward(character, challenge)
    elif random.random() < DOUBT_CHANCE:
        doubt = random.choice(doubts[character["Level"]])
        execute_challenge(character, doubt)


# AI-assisted (Claude): wrote the body from my docstring.
def check_if_goal_attained(character: dict, challenges: list) -> bool:
    """
    Check whether the player has collected all challenge rewards.

    :param character: a dictionary representing the player's character
    :param challenges: a list of all game challenges
    :precondition: character must contain an "Items" list
    :precondition: challenges must be a list
    :return: True if all rewards are collected, otherwise False

    >>> check_if_goal_attained({"Items": []}, [{}, {}, {}, {}, {}, {}])
    False
    >>> check_if_goal_attained(
    ... {"Items": ["Sword", "Key"]}, [{}, {}, {}, {}, {}, {}])
    False
    >>> check_if_goal_attained({"Items": ["A", "B", "C", "D", "E", "F"]},
    ... [{}, {}, {}, {}, {}, {}])
    True
    """
    return len(character["Items"]) == len(challenges)
