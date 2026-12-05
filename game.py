"""
Sijin Yan
A01516314

Run Aporia.
"""
from board import (describe_current_location, make_board, move_character,
                   show_guiding_light, show_map, validate_move)
from challenges import check_if_goal_attained, meet_obstacle
from character import (execute_glow_up_protocol, is_alive, make_character,
                       show_status)
from menu import get_choice, get_name
from story import (GAME_OVER, OPENING, QUIT_TEXT, VICTORY, make_challenges,
                   make_doubts)

ROWS = 5
COLUMNS = 5


def game() -> None:
    """
    Run the game from the opening to a win, a loss, or quitting.

    :precondition: all required constants and helper functions are available
    :postcondition: continue gameplay until all rewards are collected, the
                    character's HP reaches 0, or the player chooses Q
    :postcondition: display the appropriate ending message
    :return: None
    """
    challenges = make_challenges()
    doubts = make_doubts()
    board = make_board(ROWS, COLUMNS, challenges)
    move_menu = {"N": "North", "E": "East", "S": "South", "W": "West",
                 "Q": "Quit"}
    print(OPENING)
    character = make_character(get_name())
    describe_current_location(board, character)
    achieved_goal = False
    direction = ""
    while is_alive(character) and not achieved_goal and direction != "Q":
        challenge = challenges[len(character["Items"])]
        print()
        show_map(ROWS, COLUMNS, character["Location"], challenge["Location"])
        show_status(character)
        show_guiding_light(character, challenge)
        direction = get_choice(move_menu)
        if direction == "Q":
            print(f"\n{QUIT_TEXT}")
        elif validate_move(board, character, direction):
            move_character(character, direction)
            describe_current_location(board, character)
            meet_obstacle(character, challenge, doubts)
            execute_glow_up_protocol(character)
            achieved_goal = check_if_goal_attained(character, challenges)
        else:
            print("You cannot go that way. Choose another direction.")
    if achieved_goal:
        print(f"\n{VICTORY.format(name=character['Name'])}")
    elif not is_alive(character):
        print(f"\n{GAME_OVER}")


def main() -> None:
    """
    Drive the program.
    """
    game()


if __name__ == "__main__":
    main()
