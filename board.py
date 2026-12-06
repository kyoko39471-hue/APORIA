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


# AI-assisted (Claude): wrote this function, its docstring and doctests.
def validate_move(board: dict, character: dict, direction: str) -> bool:
    """
    Decide whether a move stays on the board.

    :param board: a dict from make_board
    :param character: a dict with a "Location" tuple on the board
    :param direction: "N", "E", "S", or "W"
    :precondition: board and character must come from this program
    :postcondition: check the destination without changing anything
    :return: True if the destination is on the board, otherwise False

    >>> board1 = {(0, 0): "Start", (0, 1): "Corridor"}
    >>> validate_move(board1, {"Location": (0, 0)}, "E")
    True
    >>> validate_move(board1, {"Location": (0, 0)}, "N")
    False
    """
    return get_destination(character["Location"], direction) in board


# AI-assisted (Claude): wrote this function, its docstring and doctests.
def move_character(character: dict, direction: str) -> None:
    """
    Move the character one step.

    :param character: a dict with a "Location" tuple
    :param direction: "N", "E", "S", or "W"
    :precondition: validate_move has already approved this move
    :postcondition: change the character's location to the destination
    :return: None

    >>> maya = {"Location": (2, 2)}
    >>> move_character(maya, "S")
    >>> maya["Location"]
    (3, 2)
    """
    character["Location"] = get_destination(character["Location"], direction)


# AI-assisted (Claude): wrote this function, its docstring and doctests.
def describe_current_location(board: dict, character: dict) -> None:
    """
    Print the description of the character's square.

    :param board: a dict from make_board
    :param character: a dict with a "Location" tuple on the board
    :precondition: board and character must come from this program
    :postcondition: print a blank line and the square's description,
                    without changing anything
    :return: None

    >>> board1 = {(0, 0): "Start", (0, 1): "Corridor"}
    >>> describe_current_location(board1, {"Location": (0, 1)})
    <BLANKLINE>
    Corridor
    """
    print(f"\n{board[character['Location']]}")

    # AI-assisted (Claude): wrote this function, its docstring and doctests.
    def show_guiding_light(character: dict, challenge: dict) -> None:
        """
        Print the next destination and the direction of the guiding light.

        :param character: a dict with a "Location" tuple
        :param challenge: the current challenge dict
        :precondition: the character is not standing in the challenge's room
        :postcondition: print the room's name and the light's direction,
                        without changing anything
        :return: None

        >>> tower = {"Room": "The Tower", "Location": (0, 2)}
        >>> show_guiding_light({"Location": (0, 0)}, tower)
        Next destination: The Tower.
        The guiding light points east.
        """
        direction = get_light_direction(character["Location"],
                                        challenge["Location"])
        print(NEXT_DESTINATION.format(room=challenge["Room"]))
        print(f"The guiding light points {direction}.")


# AI-assisted (Claude): wrote this function, its docstring and doctests.
def get_map_symbol(square: tuple, location: tuple, target: tuple) -> str:
    """
    Choose the map symbol for one square.

    :param square: the (row, column) tuple of the square to draw
    :param location: the character's (row, column) tuple
    :param target: the next room's (row, column) tuple
    :precondition: all three are (row, column) tuples of integers
    :postcondition: compare the square with the character and the target
    :return: "@" for the character, "*" for the next room, otherwise "."

    >>> get_map_symbol((0, 0), (0, 0), (0, 2))
    '@'
    >>> get_map_symbol((0, 2), (0, 0), (0, 2))
    '*'
    >>> get_map_symbol((3, 3), (0, 0), (0, 2))
    '.'
    """
    if square == location:
        return "@"
    if square == target:
        return "*"
    return "."


# AI-assisted (Claude): wrote this function, its docstring and doctests.
def show_map(rows: int, columns: int, location: tuple, target: tuple) -> None:
    """
    Print a map of the labyrinth with the character and the next room.

    :param rows: a positive integer for the number of rows
    :param columns: a positive integer for the number of columns
    :param location: the character's (row, column) tuple
    :param target: the next room's (row, column) tuple
    :precondition: location and target are on the board
    :postcondition: print one line of symbols per row, then the legend
    :return: None

    >>> show_map(2, 3, (1, 0), (0, 2))
    . . *
    @ . .
    @ you   * next room
    """
    for row in range(rows):
        symbols = [get_map_symbol((row, column), location, target)
                   for column in range(columns)]
        print(" ".join(symbols))
    print("@ you   * next room")


# Written by me
def get_light_direction(location: tuple, target: tuple) -> str:
    """
    Find the way the guiding light points, north or south first.

    :param location: the character's (row, column) tuple
    :param target: the next room's (row, column) tuple
    :precondition: location and target are different squares on the board
    :postcondition: compare the rows first, then the columns, without
                    changing either tuple
    :return: "north", "south", "east", or "west"

    >>> get_light_direction((0, 0), (0, 2))
    'east'
    >>> get_light_direction((2, 2), (0, 2))
    'north'
    >>> get_light_direction((1, 4), (2, 2))
    'south'
    >>> get_light_direction((3, 3), (3, 0))
    'west'
    """
    row, column = location
    target_row, target_column = target
    if row > target_row:
        return "north"
    if row < target_row:
        return "south"
    if column < target_column:
        return "east"
    return "west"
