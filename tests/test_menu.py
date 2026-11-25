"""
Test all the functions in menu.py.
"""
from menu import get_name, number_options, get_choice


# get_name()
def test_get_name_rejects_blank_and_strips_spaces(monkeypatch):
    answers = ["   ", "  Sijin  "]

    def fake_input(_prompt):
        """Return the next simulated user input."""
        return answers.pop(0)

    monkeypatch.setattr("builtins.input", fake_input)

    assert get_name() == "Sijin"


# number_options(options: list | tuple) -> dict
def test_number_options_with_multiple_choices():
    """Test numbering multiple choices starting from 1."""
    options = ("Sword", "Key", "Lantern")
    expected = {
        "1": "Sword",
        "2": "Key",
        "3": "Lantern"
    }
    assert number_options(options) == expected


def test_number_options_with_one_choice():
    """Test numbering a single choice."""
    assert number_options(["Sword"]) == {"1": "Sword"}


def test_number_options_with_empty_tuple():
    """Test that empty options return an empty dictionary."""
    assert number_options(()) == {}


def test_number_options_does_not_modify_original():
    """Test that the original list remains unchanged."""
    options = ["Sword", "Key"]
    original = options.copy()

    number_options(options)

    assert options == original


# def get_choice(menu: dict) -> str
def set_fake_input(monkeypatch, answers):
    """Replace input with predefined answers."""

    def fake_input(_prompt):
        """Return the next simulated user input."""
        return answers.pop(0)

    monkeypatch.setattr("builtins.input", fake_input)


def test_get_choice_accepts_valid_input(monkeypatch):
    """Test that a valid choice is returned."""
    menu = {"N": "North", "S": "South"}
    set_fake_input(monkeypatch, ["N"])

    assert get_choice(menu) == "N"


def test_get_choice_accepts_lowercase_and_spaces(monkeypatch):
    """Test lowercase input and surrounding spaces."""
    menu = {"N": "North", "S": "South"}
    set_fake_input(monkeypatch, [" s "])

    assert get_choice(menu) == "S"


def test_get_choice_rejects_invalid_input(monkeypatch, capsys):
    """Test that invalid input is rejected."""
    menu = {"N": "North", "S": "South"}
    set_fake_input(monkeypatch, ["7", "S"])

    assert get_choice(menu) == "S"
    assert "That is not one of the choices" in capsys.readouterr().out


def test_get_choice_rejects_blank_input(monkeypatch):
    """Test that blank input is rejected."""
    menu = {"N": "North", "S": "South"}
    set_fake_input(monkeypatch, ["", "N"])

    assert get_choice(menu) == "N"


def test_get_choice_does_not_modify_menu(monkeypatch):
    """Test that the original menu remains unchanged."""
    menu = {"N": "North", "S": "South"}
    original = menu.copy()
    set_fake_input(monkeypatch, ["N"])

    get_choice(menu)

    assert menu == original