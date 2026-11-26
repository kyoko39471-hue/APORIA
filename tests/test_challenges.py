"""
Test challenges.py
"""
from challenges import play_round


# play_round(character: dict, challenge_round: dict, damage: int) -> None
def make_test_round(options=("A", "B", "C")):
    """
    Create a sample challenge round for testing play_round.
    """
    return {"Question": "Which one?", "Options": options, "Answer": "3",
            "Hint": "Try the last one.", "Success": "Well done."}


def test_play_round_right_first_time(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "3")
    character = {"HP": 50, "Clarity": 0, "Items": []}
    play_round(character, make_test_round(), 10)
    assert character["HP"] == 50
    assert "Well done." in capsys.readouterr().out


def test_play_round_wrong_then_right(monkeypatch, capsys):
    answers = ["1", "3"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    character = {"HP": 50, "Clarity": 0, "Items": []}
    play_round(character, make_test_round(), 10)
    assert character["HP"] == 40
    assert "Hint: Try the last one." in capsys.readouterr().out


def test_play_round_stops_when_player_dies(monkeypatch):
    answers = ["1", "3"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    character = {"HP": 10, "Clarity": 0, "Items": []}
    play_round(character, make_test_round(), 10)
    assert character["HP"] == 0
    assert answers == ["3"]


def test_play_round_uses_items_when_options_empty(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "3")
    character = {"HP": 50, "Clarity": 0, "Items": ["Sword", "Key", "Lantern"]}
    play_round(character, make_test_round(options=()), 10)
    assert "3. Lantern" in capsys.readouterr().out


def test_play_round_clarity_reduces_damage(monkeypatch):
    answers = ["1", "3"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    character = {"HP": 50, "Clarity": 5, "Items": []}
    play_round(character, make_test_round(), 10)
    assert character["HP"] == 45
