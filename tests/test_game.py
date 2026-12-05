"""
Test game.py
"""
from game import game
from story import DOUBT_INTRO, GAME_OVER, QUIT_TEXT

WINNING_INPUTS = ("Maya",
                  "E", "E", "3",
                  "S", "E", "E", "4",
                  "S", "W", "W", "2",
                  "S", "W", "W", "3",
                  "E", "E", "E", "3", "4", "2",
                  "S", "E", "3", "2", "5")


# AI-assisted (Claude): wrote the tests in this file.
def test_game_quit_at_once(monkeypatch, capsys):
    answers = ["Maya", "Q"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    game()
    output = capsys.readouterr().out
    assert QUIT_TEXT in output
    assert GAME_OVER not in output


def test_game_refuses_the_north_edge(monkeypatch, capsys):
    answers = ["Maya", "N", "Q"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    game()
    assert "You cannot go that way." in capsys.readouterr().out


def test_game_board_is_five_by_five(monkeypatch, capsys):
    monkeypatch.setattr("random.random", lambda: 0.99)
    answers = ["Maya", "S", "S", "S", "S", "S", "N", "N",
               "E", "E", "E", "E", "E", "Q"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    game()
    # Walk to the bottom edge, then go up to row 2 and walk to the east edge.
    # Only the fifth step south and the fifth step east are refused.
    assert capsys.readouterr().out.count("You cannot go that way.") == 2


def test_game_refused_move_brings_no_doubt(monkeypatch, capsys):
    monkeypatch.setattr("random.random", lambda: 0.0)
    answers = ["Maya", "N", "Q"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    game()
    assert DOUBT_INTRO not in capsys.readouterr().out


def test_game_lost_in_the_first_room(monkeypatch, capsys):
    monkeypatch.setattr("random.random", lambda: 0.99)
    answers = ["Maya", "E", "E", "1", "1", "1", "1"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    game()
    assert GAME_OVER in capsys.readouterr().out
    assert answers == []


def test_game_levels_from_1_to_3(monkeypatch, capsys):
    monkeypatch.setattr("random.random", lambda: 0.99)
    answers = list(WINNING_INPUTS)
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    game()
    output = capsys.readouterr().out
    assert "You are now a Level 2 Inquirer!" in output
    assert "You are now a Level 3 Philosopher!" in output


def test_game_won_with_every_right_answer(monkeypatch, capsys):
    monkeypatch.setattr("random.random", lambda: 0.99)
    answers = list(WINNING_INPUTS)
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    game()
    assert "CONGRATULATIONS, Maya! YOU WIN!" in capsys.readouterr().out
    assert answers == []
