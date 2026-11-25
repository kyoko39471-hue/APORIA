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

## 2026-11-22 Implement story.py

**Goal:** Convert my independently finished APORIA story into Python constants and dictionaries.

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

**Prompt:** Implement number_options in menu.py. Keep my signature, docstring and
doctests. Keys are strings starting at "1". Use a dictionary comprehension.

**AI returned:** Implemented number_options using a dictionary comprehension and enumerate.

**Kept:** Kept the dictionary comprehension, enumerate method.

**Changed:** No changes to the implementation.

**Rejected:** None.

**Verified:** Tested number_options using unit tests. All unit tests passed.

## 2026-11-25 get_choice

**Goal:** map every coordinate on the board to a room description.

**Prompt:** Implement only get_choice in menu.py. Keep my signature and docstring.
Print each entry as "key. description" with an f-string. Ignore surrounding
spaces and letter case, so "s" and "S" both work. If the input is not a key,
say "That is not one of the choices. Try again." and ask again.

**AI returned:** Implemented get_choice() using a for loop to display menu options.

**Kept:** Kept the for loop to display menu options.

**Changed:** No changes to the implementation.

**Rejected:** None.

**Verified:** I did all the unit tests.

