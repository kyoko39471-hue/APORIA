## What I learned (ignore this for prompt journals below)

1. I named my test as tests.py which didn't work.
   Name each new test file test_<module>.py (e.g. test_menu.py for menu.py, not tests.py)
   and start every test function with test_.
2. `enumerate()` is such a great built-in function for this game that I kept it when AI used it.
   It can loop through an iterable and both return an index and the item at the same time.
   So how to use it? Simple. Get a for loop.
   ```
   fruits = ["apple", "banana", "cherry"]

   for index, fruit in enumerate(fruits):
        print(index, fruit)
   ```
3. I know this is basic knowledge, but I'd like to remind myself that helper modules do not need main
   functions! game.py imports and uses functions from other modules I and AI wrote.
4. `.update()`method for dict. Modify a dict by adding new key-value pairs or overwriting existing
   ones. eg. `user.update({"role": "Admin", "active": True})`
5. The difficulty lies in the design of the architecture of the program,
   not the execution of functions.
6. multiline string template: AI used it in story.py.
   ```
   REWARD = """You found: {reward}
   {inscription}"""
   ```
   How to use it:
   ```
   reward = REWARD.format(reward=challenge["Reward"],
                          inscription=challenge["Inscription"])
   print(f"\n{reward}")
   ```
7. `<BLANKLINE>` stands for the empty line that \n prints before "You found"

## 2026-11-22 Implement story.py

**Goal:** Convert my independently finished APORIA story into Python constants and dictionaries.

**I wrote:** The story in `APORIA_STORY.md`, the module docstring, and the first
two constants.

**Prompt:**

```text
  Let's code!
  I've written the complete story of my game in APORIA_STORY.md. 
  Please use it to implement story.py, a file only containing all the texts for the game.
  I've already started story.py with the module docstring and two constants. Keep my existing code.
  Preserve my original wording, dialogue, humor and narrative order. 
  Do not rewrite, summarize or add story content.
  Do not modify other files at this stage. 
  Keep each Python source code line under 79 characters without changing the intended display text.
```

**AI returned**:

    - Story constants
    - six challenges 
    - six stray doubts.

**Kept**: The constants and dictionary structures, which match my original game design.

Changed: None yet.

Rejected: None.

## 2026-11-24 menu.py

**Goal:** Ask the player for a non-blank name.

**I wrote:** The signature and docstring of `get_name`.

**Prompt**

```text
get_name
Implement only get_name in menu.py. Keep my signature and docstring.
Use NAME_PROMPT from story.py. Remove surrounding spaces with strip.
If the name is blank, ask again with the same prompt. Use a while loop,
no recursion. Do not change other functions. 
```

**AI returned:** AI did not give meaningful prompt to the user when they enter empty string.

**Kept:** the while loop

**Changed:** add a print if the input is blank

**Rejected:** none

**Verified:** because this function deals solely with input, adding doctest is hard.
So I did a unit test.

## 2026-11-25 number_options

**Goal:** map every coordinate on the board to a room description.

**I wrote:** The signature, docstring, and doctests.

**Prompt:** Implement number_options in menu.py. Keep my signature, docstring and
doctests. Keys are strings starting at "1". Use a dictionary comprehension.

**AI returned:** Implemented number_options using a dictionary comprehension and enumerate.

**Kept:** Kept the dictionary comprehension, enumerate method.

**Changed:** No changes to the implementation.

**Rejected:** None.

**Verified:** Tested number_options using unit tests. All unit tests passed.

## 2026-11-25 get_choice

**Goal:** map every coordinate on the board to a room description.

**I wrote:** The signature and docstring.

**Prompt:** Implement only get_choice in menu.py. Keep my signature and docstring.
Print each entry as "key. description" with an f-string. Ignore surrounding
spaces and letter case, so "s" and "S" both work. If the input is not a key,
say "That is not one of the choices. Try again." and ask again.

**AI returned:** Implemented `get_choice()` using a for loop to display menu options.

**Kept:** Kept the for loop to display menu options.

**Changed:** No changes to the implementation.

**Rejected:** None.

**Verified:** I did all the unit tests.

## 2026-11-25 get_level_stats

Written by me. I need to set up each level's data. 

## 2026-11-25 make_character

Written by me again. Initial setup.

## 2026-11-25 is_alive and take_damage

The functions are very straightforward (one line for each). I wrote them by myself.

## 2026-11-25 play_round

**Goal:** Ask challenge question until the player answers correctly or HP becomes 0.

**I wrote:** The signature and docstring.

**Prompt1:** Please generate unit tests for this function based on the docstrings:
`play_round(character: dict, challenge_round: dict, damage: int) -> None`

**Prompt2:** Please implement this function based on the docstrings and unit tests I provided:
`play_round(character: dict, challenge_round: dict, damage: int) -> None`

**AI returned:** the full code as well as error message:
“The function is in character.py, but it does not seem to belong to the character profile.”

**Kept:** The code.

**Changed:** 1) Add docstrings to unit tests. 2) change the function and its import to `challenges.py` 
    3) Move unit tests to `test_challenges.py`

**Rejected:** None

**Verified:** Passed 5 unit tests.


## 2026-11-25 execute_challenge

**Goal:** Show the intro, apply the first arrow, then play each round while alive.

**I wrote:** The signature, docstring, and doctest. AI corrected the doctest.

**Prompt**:Based on the docstring for execute_challenge, write unit tests first
and then complete the function.

**AI returned:** Six unit tests in `tests/test_challenges.py`, written first
(all six failed before the code existed), then the five-line body. AI also
removed the `"First arrow"` key and the `Ouch.` lines from my doctest, because
the rooms in `story.py` have no such key: the first-arrow line is already the
last line of each Intro.

**Kept:** The six tests, the body, and the corrected doctest.

**Changed:** None.

**Rejected:** None.

**Verified:** All 21 unit tests and the doctests pass.


## 2026-11-25 collect_reward

I wrote them by myself first and then let AI review it for me.

**Goal:** Add the reward item, restore HP to Max HP, and show the reward text.

**I wrote:** The function, its docstring, and its first doctests.

**Prompt**: I finished collect_reward. Then: I fixed the function, can you
look it up

**AI returned:** "Your collect_reward is correct."
"One thing is missing: the player never sees the reward."
AI suggested two lines that fill the `REWARD` template from `story.py` with
the reward and inscription, and print it. After my fix, two doctests failed
with `KeyError: 'Inscription'`, and AI gave a corrected doctest.

**Kept:** The `REWARD` lines and the corrected doctest.

**Changed:** None.

**Rejected:** None.

**Verified:** All 10 doctests in `challenges.py` pass.

## 2026-11-30 character_has_leveled

Written by me.

## 2026-11-30 execute_glow_up_protocol

**Goal:** Apply the next level when a level-up is due, and show the level-up
message.

**I wrote:** The first draft: the signature, the summary line, and the lines that
raise the level and update the stats.

**Prompt:** all right. write the function for me. and update it in prompt.md

**AI returned:** My draft already raised the level and updated Title, Max HP,
Clarity and HP from `get_level_stats`. AI added the `LEVEL_UP` message from
`story.py`, completed the docstring, and wrote two doctests (Level 1 to 2,
and no change at Level 3).

**Kept:** All of it.

**Changed:** None.

**Rejected:** None.

**Verified:** All 23 doctests in `character.py` and all 21 unit tests pass.
A character with 1, 2, 3 and 6 items levels up only at 1 and 3 items.

## 2026-12-01 show_status

**Goal:** Print a one-line status before each move.

**I wrote:** The signature and the description in my prompt. AI wrote the
docstring and doctests.

**Prompt:** Implement show_status(character: dict) -> None in character.py.
Print a single status line displaying the character's Name, Title, Level,
current HP/Max HP, Clarity, and number of collected Items.

**AI returned:** One print with five f-string pieces, a docstring, and two
doctests. The line looks like
`Maya | Level 2 Inquirer | HP 80/100 | Clarity 5 | Items 1`. AI put Level
before Title to match my design, and showed "Items 1" instead of "Items 1/6"
so the number of rooms is not hard-coded.

**Kept:** All of it.

**Changed:** None.

**Rejected:** None.

**Verified:** 2 doctests in `character.py` pass.

## 2026-12-04 check_if_goal_attained

**Goal:** Decide whether the player has collected every reward.

**I wrote:** The signature, docstring, and three doctests.

**Prompt:** based on my docstring and doctests in challenge.py, implement
check_if_goal_attained(character: dict, challenges: list) -> bool. Return True
when the player has collected all rewards (one item per challenge), otherwise
return False. Use len(character["Items"]) and len(challenges) to check
progress.

**AI returned:** A one-line body that compares the two lengths, and two unit
tests that use the real challenges from `story.py`: every reward collected,
and one reward missing.

**Kept:** All of it.

**Changed:** None.

**Rejected:** None.

**Verified:** All 13 doctests in `challenges.py` and all 23 unit tests pass.

## 2026-12-04 game

Written by me.