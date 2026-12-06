"""
Test board.py
"""
from board import (describe_current_location, get_destination, make_board,
                   move_character, show_guiding_light, show_map,
                   validate_move)
from story import CORRIDORS, COURTYARD, make_challenges


# AI-assisted (Claude): wrote the tests in this file.
def test_make_board_has_every_square():
    board = make_board(5, 5, make_challenges())
    assert len(board) == 25


def test_make_board_start_is_courtyard():
    board = make_board(5, 5, make_challenges())
    assert board[(0, 0)] == COURTYARD


def test_make_board_places_every_room():
    challenges = make_challenges()
    board = make_board(5, 5, challenges)
    for challenge in challenges:
        assert board[challenge["Location"]].startswith(challenge["Room"])


def test_make_board_other_squares_are_corridors():
    challenges = make_challenges()
    board = make_board(5, 5, challenges)
    rooms = [challenge["Location"] for challenge in challenges] + [(0, 0)]
    corridors = [board[square] for square in board if square not in rooms]
    assert len(corridors) == 18
    for corridor in corridors:
        assert corridor in CORRIDORS


def test_get_destination_south():
    assert get_destination((2, 2), "S") == (3, 2)


def test_validate_move_refuses_every_edge():
    board = make_board(5, 5, [])
    assert not validate_move(board, {"Location": (0, 2)}, "N")
    assert not validate_move(board, {"Location": (2, 4)}, "E")
    assert not validate_move(board, {"Location": (4, 2)}, "S")
    assert not validate_move(board, {"Location": (2, 0)}, "W")


def test_validate_move_allows_every_direction_in_the_middle():
    board = make_board(5, 5, [])
    for direction in ("N", "E", "S", "W"):
        assert validate_move(board, {"Location": (2, 2)}, direction)


def test_move_character_changes_only_the_location():
    maya = {"Location": (0, 0), "HP": 50}
    move_character(maya, "E")
    assert maya == {"Location": (0, 1), "HP": 50}


def test_describe_current_location_at_the_start(capsys):
    board = make_board(5, 5, make_challenges())
    describe_current_location(board, {"Location": (0, 0)})
    assert capsys.readouterr().out == f"\n{COURTYARD}\n"


def test_show_guiding_light_to_the_first_room(capsys):
    tower = make_challenges()[0]
    show_guiding_light({"Location": (0, 0)}, tower)
    output = capsys.readouterr().out
    assert "Next destination: The Tower of Self-Reliance." in output
    assert "The guiding light points east." in output


def test_show_map_at_the_start(capsys):
    show_map(5, 5, (0, 0), (0, 2))
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "@ . * . ."
    assert lines[1] == ". . . . ."
    assert len(lines) == 6
