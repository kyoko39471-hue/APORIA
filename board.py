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


# AI-assisted (Claude): wrote this function, its docstring and doctests.
def get_destination(location: tuple, direction: str) -> tuple:
    """
    Find the square one step away in the given direction.

    :param location: a (row, column) tuple of integers
    :param direction: "N", "E", "S", or "W"
    :precondition: row 0 is the top row, so north makes the row smaller
    :postcondition: add the direction's change to the row or the column
    :return: the (row, column) tuple one step away, which may be off the board

    >>> get_destination((2, 2), "N")
    (1, 2)
    >>> get_destination((2, 2), "E")
    (2, 3)
    >>> get_destination((0, 0), "W")
    (0, -1)
    """
    changes = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
    row_change, column_change = changes[direction]
    return location[0] + row_change, location[1] + column_change

