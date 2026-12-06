"""
Build the labyrinth, move the character, and show the guiding light.
"""
import random

from character import START
from story import CORRIDORS, COURTYARD, DOOR, NEXT_DESTINATION


# AI-assisted (Claude): wrote this function, its docstring and doctests.
def make_board(rows: int, columns: int, challenges: list) -> dict:
    """
    Create the labyrinth: a description for every square.

    :param rows: a positive integer for the number of rows
    :param columns: a positive integer for the number of columns
    :param challenges: a list of challenge dicts from make_challenges
    :precondition: every challenge has a "Room" and a "Location" on the board
    :postcondition: give the start square the courtyard, each challenge
                    square its door line, and every other square a random
                    corridor, without changing the challenges
    :return: a dict mapping (row, column) tuples to descriptions

    >>> tower = {"Room": "The Tower", "Location": (1, 2)}
    >>> board1 = make_board(2, 3, [tower])
    >>> len(board1)
    6
    >>> board1[(1, 2)]
    'The Tower. Its door opens only for the guiding light.'
    >>> board1[(0, 1)] in CORRIDORS
    True
    """
    board = {(row, column): random.choice(CORRIDORS)
             for row in range(rows) for column in range(columns)}
    board[START] = COURTYARD
    for challenge in challenges:
        board[challenge["Location"]] = DOOR.format(room=challenge["Room"])
    return board

