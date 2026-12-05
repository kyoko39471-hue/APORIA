"""
Test challenges.py
"""
from story import make_challenges
from challenges import (check_if_goal_attained, execute_challenge,
                        meet_obstacle, play_round)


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


# execute_challenge(character: dict, challenge: dict) -> None
# AI-assisted (Claude): wrote these tests from the docstring.
def make_test_challenge(rounds):
    """
    Create a sample challenge with the given rounds for execute_challenge.
    """
    return {"Intro": "A monster appears.", "Damage": 10, "Rounds": rounds}


def test_execute_challenge_prints_intro(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "3")
    character = {"HP": 50, "Clarity": 0, "Items": []}
    execute_challenge(character, make_test_challenge([make_test_round()]))
    assert "A monster appears." in capsys.readouterr().out


def test_execute_challenge_first_arrow_ignores_clarity(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "3")
    character = {"HP": 50, "Clarity": 5, "Items": []}
    execute_challenge(character, make_test_challenge([make_test_round()]))
    assert character["HP"] == 40


def test_execute_challenge_both_arrows(monkeypatch):
    answers = ["1", "3"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    character = {"HP": 50, "Clarity": 0, "Items": []}
    execute_challenge(character, make_test_challenge([make_test_round()]))
    assert character["HP"] == 30


def test_execute_challenge_plays_every_round(monkeypatch, capsys):
    answers = ["3", "3"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    character = {"HP": 50, "Clarity": 0, "Items": []}
    rounds = [make_test_round(), make_test_round()]
    execute_challenge(character, make_test_challenge(rounds))
    assert answers == []
    assert capsys.readouterr().out.count("Well done.") == 2


def test_execute_challenge_dies_on_first_arrow(monkeypatch):
    answers = ["3"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    character = {"HP": 10, "Clarity": 0, "Items": []}
    execute_challenge(character, make_test_challenge([make_test_round()]))
    assert character["HP"] == 0
    assert answers == ["3"]


def test_execute_challenge_skips_rounds_after_death(monkeypatch):
    answers = ["1", "3", "3"]
    monkeypatch.setattr("builtins.input", lambda prompt: answers.pop(0))
    character = {"HP": 20, "Clarity": 0, "Items": []}
    rounds = [make_test_round(), make_test_round()]
    execute_challenge(character, make_test_challenge(rounds))
    assert character["HP"] == 0
    assert answers == ["3", "3"]


# check_if_goal_attained(character: dict, challenges: list) -> bool
# AI-assisted (Claude): wrote these tests.
def test_check_if_goal_attained_with_every_reward():
    challenges = make_challenges()
    rewards = [challenge["Reward"] for challenge in challenges]
    assert check_if_goal_attained({"Items": rewards}, challenges)


def test_check_if_goal_attained_one_reward_missing():
    challenges = make_challenges()
    rewards = [challenge["Reward"] for challenge in challenges[:-1]]
    assert not check_if_goal_attained({"Items": rewards}, challenges)

