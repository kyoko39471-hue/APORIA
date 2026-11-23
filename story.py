"""
Store the story text for APORIA.
"""

OPENING = """A P O R I A (ἀπορία)
(Greek: a state of perplexity, with no clear way forward)
    
Ji-Woo is a Korean computer science student in Vancouver.
Her name means wisdom and rain. Lately, it has only rained.
Her darkest thoughts have built a labyrinth in her mind.

You are her friend. In here, you feel every blow she feels.
Break the curse of six thought monsters
and restore joy to Ji-Woo's world.

Every monster shoots two arrows.
The first is the hurt. Nobody can dodge it.
The second is believing what the monster says about it.
That one, you can learn to stop."""

NAME_PROMPT = "What is your name, friend?"

COURTYARD = """THE COURTYARD OF CLOUDED THOUGHTS
Low clouds press against the walls of a wide courtyard.
Beyond the arch, six voices argue in the rain.
A small light waits at your feet. It seems to know the way."""

# AI-assisted (Claude): arranged the story into the constants below.
CORRIDORS = (
    "Rain taps against the windows of an empty corridor.",
    "Unfinished notes cover the walls. A clear path runs between them.",
    "Fragments of Ji-Woo's thoughts echo here, too faint to take shape.",
    "A quiet landing between chambers. For a moment, the voices fade.",
)

# Text in braces is filled in with str.format.
NEXT_DESTINATION = "Next destination: {room}."

DOOR = "{room}. Its door opens only for the guiding light."

REWARD = """You found: {reward}
{inscription}"""

LEVEL_UP = """You are now a Level {level} {title}!
Max HP rises to {max_hp}. Clarity rises to {clarity}."""

# Room 1
TOWER_INTRO = """Ji-Woo sits behind a locked door with a bug she cannot fix.
A bell marked "Call for Help" hangs beside her,
its rope tied just out of reach.

The Monster of Rugged Individualism blocks the door,
wearing a medal it awarded itself.
"Anyone who asks for help is not truly capable.
Ask, and you will only prove that you are weak."

The words land before you can think."""

TOWER_QUESTION = "Four mirrors light up. Which one proves the monster wrong?"

TOWER_OPTIONS = (
    "Ji-Woo never asks, because she fears being judged.",
    "A classmate does her whole assignment while she rests.",
    "A skilled programmer asks for a review, then fixes the bug.",
    "Ji-Woo works alone longer than anyone else.",
)

TOWER_HINT = "You need someone who asks for help AND is capable."

TOWER_SUCCESS = """\
"Seeking help and being capable can both be true."
The armour cracks, and the monster collapses.
Ji-Woo looks up. "Could someone look at this with me?"
Idea revealed: Counterexample. One is enough to break an "anyone"."""

TOWER_INSCRIPTION = """\
"Even this sword had help from a blacksmith."
Its first cut frees the rope of the bell."""

# Room 2
HALL_INTRO = """Ji-Woo's campus map works, and every required test passes.
Yet she is redrawing the library icon for the forty-first time.
The deadline is close enough to hear.
On the gate, someone has scratched: AND is_perfect.

The Gatekeeper of Perfection bars the way, polishing its own keyhole.
"This work is not perfect. Therefore, it has no value."

Her work suddenly looks worthless, even to you."""

HALL_QUESTION = "Which hidden premise does this argument need?"

HALL_OPTIONS = (
    "All perfect work has value.",
    "No work is perfect.",
    "Some imperfect work has value.",
    "Only perfect work has value.",
)

HALL_HINT = (
    'Add each premise to the argument. Which one forces "no value"?'
)

HALL_SUCCESS = """\
"You showed that it is imperfect.
You did not show that it is worthless."
The words AND is_perfect fade from the gate.
Ji-Woo presses Submit. "The icon is crooked. I can live with that."
Idea revealed: Nirvana Fallacy. Good is rejected for not being ideal."""

HALL_INSCRIPTION = '"Not flawless. Still opens doors."'

# Room 3
CLIFF_INTRO = """\
Fog swallows the cliff. An exam lies at your feet: 50 out of 100.
Ahead, a bridge of planks flickers in and out of the mist.

The Mistbound Prophet rises. With every "therefore", a plank appears.
"She scored 50. Therefore, she lost half the marks.
Therefore, she will do no better next time.
Therefore, nobody will hire her. Therefore, her life is ruined."

You see the number 50, and your stomach drops."""

CLIFF_QUESTION = (
    'Which is the FIRST "therefore" that the exam does not support?'
)

CLIFF_OPTIONS = (
    "She lost half the marks.",
    "She will do no better next time.",
    "Nobody will hire her.",
    "Her life is ruined.",
)

CLIFF_HINT = "Walk the bridge one plank at a time. Which plank breaks first?"

CLIFF_SUCCESS = """The first plank holds. The second was never there.
"You showed what might happen. You did not show what must."
Ji-Woo folds the exam in half. "It hurt. It is not a prophecy."
Idea revealed: Slippery Slope. Test every "therefore"."""

CLIFF_INSCRIPTION = """\
"Future not included."
It lights the next few steps, and stops there."""

# Room 4
CHAIRS_INTRO = """\
Three chairs surround a desk piled with work. Only one is warm.
Ji-Woo's teammates did nothing, and the grade was poor.

The Wraith of Bitter Outrage tugs at broken puppet strings,
desperate to make the empty chairs move.
"THESE teammates let her down.
Therefore, NOBODY can be trusted. Quit, Ji-Woo!"

The unfairness burns, because it is real."""

CHAIRS_QUESTION = (
    "Its anger is fair, but its argument leaps. "
    "Which item exposes the leap?"
)

CHAIRS_HINT = (
    "Look closely at THESE and NOBODY. You need something to see by."
)

CHAIRS_SUCCESS = """The lantern lights up two words: THESE and NOBODY.
"These teammates let her down. That does not prove everyone will."
The strings fall. The unfairness is real, but it does not decide her future.
Ji-Woo sends her work records to her teacher.
"I can be angry, and I can still keep going."
Idea revealed: Hasty Generalization. A few cases are not every case."""

CHAIRS_INSCRIPTION = """Buttons: TEAMMATES, GRADES, WEATHER, MY NEXT ACTION.
Only the last one works.
"Warranty: does not support other people.\""""

# Room 5
FUTURE_INTRO = """A clock ticks above torn plans and unanswered messages.
Every doorway is marked FUTURE UNCERTAIN.

The Monster of Nihilism lifts its hollow face.
An empty graduation gown hangs from its shoulders.
"AI will take every job. Nothing matters. Why bother trying?"
Three chains guard it: NO GUARANTEES, NO CONTROL, NO MEANING.

The clock ticks louder, and something in you goes quiet."""

GUARANTEES_QUESTION = """The chain NO GUARANTEES tightens.
"The future is uncertain. Therefore, it is hopeless."
Which item breaks this chain?"""

GUARANTEES_HINT = (
    "Uncertain and hopeless differ. What shows only the evidence?"
)

GUARANTEES_SUCCESS = (
    '"Not knowing what will happen does not prove that nothing good can."'
)

CONTROL_QUESTION = """The chain NO CONTROL tightens.
"You cannot command the job market.
Therefore, nothing you do counts."
Which item breaks this chain?"""

CONTROL_HINT = "Most of its buttons do nothing. One works."

CONTROL_SUCCESS = (
    '"I cannot command the job market. '
    'I can choose what to practise next."'
)

MEANING_QUESTION = """The chain NO MEANING tightens.
"No task settles the meaning of life.
Therefore, none is worth finishing."
Which item breaks this chain?"""

MEANING_HINT = "A drawer in the desk is locked. Something crooked might fit."

MEANING_SUCCESS = """The drawer holds one small, unfinished task.
"A task need not settle the meaning of life to be worth finishing."

The last chain falls. Ji-Woo faces the hollow figure.
"There is no guarantee. I can still choose what I care about."
The empty gown falls to the floor.
Idea revealed: Existentialism. Meaning can be chosen, not just found."""

FUTURE_INSCRIPTION = """\
"Existence precedes essence."
It has already started a sentence: "I will become ...\""""

# Room 6
BOSS_INTRO = """The rain has stopped. The light is golden.
All six monsters are gone, and Ji-Woo is laughing.
CONGRATULATIONS! YOU WIN!

...

But you count only five items in your bag.
The small light that led you here has gone out.
And neither of you remembers walking in here.

THE ROOM WITHOUT RAIN
The gold peels away. A pearl stands open, just Ji-Woo's size.

The Eternal Comforter opens its silver arms.
"You came to restore joy, friend. Was that not joy?
Step into the pearl. You will be loved. You will never fail.
You will not even remember stepping in.
Stay, Ji-Woo. Let me take the rain out of your name."

It does not strike. It sings, and you ache to stay."""

FEELING_QUESTION = """\
"It felt exactly like winning.
Only the feeling matters.
Therefore, my victory is as good as a real one."

Grant that it felt exactly like winning.
Which claim must she challenge?"""

FEELING_OPTIONS = (
    "A real victory can feel good too.",
    "It felt exactly like winning.",
    "Only the feeling matters.",
    "The labyrinth outside is painful.",
)

FEELING_HINT = (
    "You granted the feeling. What else does the argument lean on?"
)

FEELING_SUCCESS = (
    '"I do not only want to feel that I did it. I want to have done it."'
)

THREAD_QUESTION = """\
The Comforter spins a silver thread around Ji-Woo's hand.
"You long to feel loved. I can give you that feeling.
Therefore, I can give you everything you want from love."

Which hidden premise does this argument need?"""

THREAD_OPTIONS = (
    "Feeling loved is pleasant.",
    "All she wants from love is the feeling.",
    "Real love always lasts.",
    "Some people feel loved without being loved.",
)

THREAD_HINT = "What would a perfect imitation still be missing?"

THREAD_SUCCESS = """\
"I do not only want to feel loved. I want someone to be there."
The thread snaps. Ji-Woo takes your hand instead."""

PEN_QUESTION = """\
"Every future here is already written, and every one is perfect.
What could you possibly add?"

Which item answers the Comforter?"""

PEN_HINT = (
    "Everything here is already written. "
    "What could write something new?"
)

PEN_SUCCESS = """The pen finishes its sentence in Ji-Woo's own hand:
"I will become what I write next."

"I do not only want a perfect life.
I want a life I can choose, even when it is hard.
And I am keeping the rain. It is half of my name."

The pearl closes, empty. Somewhere above, it begins to rain.
The small light flickers on.
Idea revealed: The Experience Machine.
A good life is more than a good feeling."""

BOSS_INSCRIPTION = '"Contains bitterness. Also contains chocolate."'

# Endings
VICTORY = """\
               \\   |   /
                .-"-.
           ---  (   )  ---
                '-.-'
               /   |   \\
          '    '    '    '    '
       '    '    '    '    '    '
     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

THE SUNLIT SANCTUARY
Sun and rain fall together.
You count six items in your bag, and remember every step.

Aristotle's Slightly Uncomfortable Chair waits by the window.
"Comfortable enough to rest. Uncomfortable enough to leave."

You came to restore joy. You did something harder:
you helped her choose a life where joy is possible.

Ji-Woo breaks the chocolate in two and hands you half.
The small light that led you here drifts home to her.
It was hers all along.

Title earned: Guardian of Clear Thinking
CONGRATULATIONS, {name}! YOU WIN!"""

GAME_OVER = """The voices grow too loud, and you lose heart for today.
You and Ji-Woo sit down together on the wet stones.
The small light sits with you.

This does not prove that she cannot do it.
It proves that today was heavy.

GAME OVER"""

QUIT_TEXT = """You step out of the labyrinth. Ji-Woo waves.
She will be here when you come back."""

# Stray Doubts
DOUBT_INTRO = "A stray doubt brushes past. It stings."

DOUBT_SUCCESS = "The doubt drifts away."

MIND_READING_QUESTION = (
    '"The TA sighed when I raised my hand. The TA thinks I am stupid."\n'
    "How do you answer?"
)

MIND_READING_OPTIONS = (
    "I heard a sigh. I did not hear a thought.",
    "If I never ask again, nobody will think that.",
)

MIND_READING_HINT = "Which part did she actually observe?"

COMPARISON_QUESTION = (
    '"Everyone else finished the lab in an hour. '
    'I am the only slow one."\n'
    "How do you answer?"
)

COMPARISON_OPTIONS = (
    "I only need to be faster than somebody.",
    "I saw three people finish. I did not see everyone.",
)

COMPARISON_HINT = 'How many people is "everyone"?'

DOUBLE_STANDARD_QUESTION = (
    '"I got 90, but the quiz was easy, so it does not count."\n'
    "How do you answer?"
)

DOUBLE_STANDARD_OPTIONS = (
    "One ruler for both: if easy wins don't count, "
    "easy losses don't either.",
    "From now on, only hard quizzes matter.",
)

DOUBLE_STANDARD_HINT = "Would she excuse a bad grade in the same way?"

FAIR_WORRY_QUESTION = """\
"The assignment is due at midnight and I have not started.
I should be concerned."
How do you answer?"""

FAIR_WORRY_OPTIONS = (
    "That is just negative thinking. Ignore it.",
    "This one is fair. Open the editor.",
)

FAIR_WORRY_HINT = "Not every dark thought is a lie."

SUNK_COST_QUESTION = (
    '"I spent two years on this. '
    'If I change direction, they were wasted."\n'
    "How do you answer?"
)

SUNK_COST_OPTIONS = (
    "Then I must never change direction.",
    "The years are spent either way. What I learned comes with me.",
)

SUNK_COST_HINT = "Which choice gives the years back?"

FRAUD_QUESTION = """\
"If I were a fraud, I would feel like one.
I feel like one. So I am one."
How do you answer?"""

FRAUD_OPTIONS = (
    "Honest beginners feel that way too.",
    "Once the feeling stops, I will be an expert.",
)

FRAUD_HINT = "Could the same feeling have another cause?"


# AI-assisted (Claude): arranged the challenges into a list of dictionaries.
def make_challenges() -> list:
    """
    Create the six challenges in the order the player must complete them.

    An empty "Options" tuple means the player chooses from their own items.

    :postcondition: create each challenge with a room, location, damage,
                    intro, rounds, reward, and inscription
    :return: a list of six dictionaries

    >>> len(make_challenges())
    6
    >>> make_challenges()[0]["Room"]
    'The Tower of Self-Reliance'
    >>> make_challenges()[-1]["Reward"]
    'Bittersweet Chocolate of Reality'
    """
    return [
        {
            "Room": "The Tower of Self-Reliance",
            "Location": (0, 2),
            "Damage": 10,
            "Intro": TOWER_INTRO,
            "Rounds": [
                {
                    "Question": TOWER_QUESTION,
                    "Options": TOWER_OPTIONS,
                    "Answer": "3",
                    "Hint": TOWER_HINT,
                    "Success": TOWER_SUCCESS,
                },
            ],
            "Reward": "Sword of Seeking Help",
            "Inscription": TOWER_INSCRIPTION,
        },
        {
            "Room": "The Hall of Endless Revisions",
            "Location": (1, 4),
            "Damage": 20,
            "Intro": HALL_INTRO,
            "Rounds": [
                {
                    "Question": HALL_QUESTION,
                    "Options": HALL_OPTIONS,
                    "Answer": "4",
                    "Hint": HALL_HINT,
                    "Success": HALL_SUCCESS,
                },
            ],
            "Reward": "Finish Key",
            "Inscription": HALL_INSCRIPTION,
        },
        {
            "Room": "The Cliff of Foregone Conclusions",
            "Location": (2, 2),
            "Damage": 20,
            "Intro": CLIFF_INTRO,
            "Rounds": [
                {
                    "Question": CLIFF_QUESTION,
                    "Options": CLIFF_OPTIONS,
                    "Answer": "2",
                    "Hint": CLIFF_HINT,
                    "Success": CLIFF_SUCCESS,
                },
            ],
            "Reward": "Lantern of Evidence",
            "Inscription": CLIFF_INSCRIPTION,
        },
        {
            "Room": "The Room of Empty Chairs",
            "Location": (3, 0),
            "Damage": 30,
            "Intro": CHAIRS_INTRO,
            "Rounds": [
                {
                    "Question": CHAIRS_QUESTION,
                    "Options": (),
                    "Answer": "3",
                    "Hint": CHAIRS_HINT,
                    "Success": CHAIRS_SUCCESS,
                },
            ],
            "Reward": "Stoic Remote of Limited Control",
            "Inscription": CHAIRS_INSCRIPTION,
        },
        {
            "Room": "The Hall of Unwritten Futures",
            "Location": (3, 3),
            "Damage": 30,
            "Intro": FUTURE_INTRO,
            "Rounds": [
                {
                    "Question": GUARANTEES_QUESTION,
                    "Options": (),
                    "Answer": "3",
                    "Hint": GUARANTEES_HINT,
                    "Success": GUARANTEES_SUCCESS,
                },
                {
                    "Question": CONTROL_QUESTION,
                    "Options": (),
                    "Answer": "4",
                    "Hint": CONTROL_HINT,
                    "Success": CONTROL_SUCCESS,
                },
                {
                    "Question": MEANING_QUESTION,
                    "Options": (),
                    "Answer": "2",
                    "Hint": MEANING_HINT,
                    "Success": MEANING_SUCCESS,
                },
            ],
            "Reward": "Sartre's Pen of Unwritten Possibilities",
            "Inscription": FUTURE_INSCRIPTION,
        },
        {
            "Room": "The Sunlit Sanctuary",
            "Location": (4, 4),
            "Damage": 35,
            "Intro": BOSS_INTRO,
            "Rounds": [
                {
                    "Question": FEELING_QUESTION,
                    "Options": FEELING_OPTIONS,
                    "Answer": "3",
                    "Hint": FEELING_HINT,
                    "Success": FEELING_SUCCESS,
                },
                {
                    "Question": THREAD_QUESTION,
                    "Options": THREAD_OPTIONS,
                    "Answer": "2",
                    "Hint": THREAD_HINT,
                    "Success": THREAD_SUCCESS,
                },
                {
                    "Question": PEN_QUESTION,
                    "Options": (),
                    "Answer": "5",
                    "Hint": PEN_HINT,
                    "Success": PEN_SUCCESS,
                },
            ],
            "Reward": "Bittersweet Chocolate of Reality",
            "Inscription": BOSS_INSCRIPTION,
        },
    ]


# AI-assisted (Claude): arranged the doubts into a dictionary by level.
def make_doubts() -> dict:
    """
    Create the "Stray Doubts" for each level.

    :postcondition: create each doubt with a damage, intro, and one round
    :return: a dictionary that maps each level to a list of two doubts

    >>> len(make_doubts())
    3
    >>> len(make_doubts()[1])
    2
    >>> make_doubts()[3][0]["Damage"]
    15
    """
    return {
        1: [
            {
                "Damage": 5,
                "Intro": DOUBT_INTRO,
                "Rounds": [
                    {
                        "Question": MIND_READING_QUESTION,
                        "Options": MIND_READING_OPTIONS,
                        "Answer": "1",
                        "Hint": MIND_READING_HINT,
                        "Success": DOUBT_SUCCESS,
                    },
                ],
            },
            {
                "Damage": 5,
                "Intro": DOUBT_INTRO,
                "Rounds": [
                    {
                        "Question": COMPARISON_QUESTION,
                        "Options": COMPARISON_OPTIONS,
                        "Answer": "2",
                        "Hint": COMPARISON_HINT,
                        "Success": DOUBT_SUCCESS,
                    },
                ],
            },
        ],
        2: [
            {
                "Damage": 10,
                "Intro": DOUBT_INTRO,
                "Rounds": [
                    {
                        "Question": DOUBLE_STANDARD_QUESTION,
                        "Options": DOUBLE_STANDARD_OPTIONS,
                        "Answer": "1",
                        "Hint": DOUBLE_STANDARD_HINT,
                        "Success": DOUBT_SUCCESS,
                    },
                ],
            },
            {
                "Damage": 10,
                "Intro": DOUBT_INTRO,
                "Rounds": [
                    {
                        "Question": FAIR_WORRY_QUESTION,
                        "Options": FAIR_WORRY_OPTIONS,
                        "Answer": "2",
                        "Hint": FAIR_WORRY_HINT,
                        "Success": DOUBT_SUCCESS,
                    },
                ],
            },
        ],
        3: [
            {
                "Damage": 15,
                "Intro": DOUBT_INTRO,
                "Rounds": [
                    {
                        "Question": SUNK_COST_QUESTION,
                        "Options": SUNK_COST_OPTIONS,
                        "Answer": "2",
                        "Hint": SUNK_COST_HINT,
                        "Success": DOUBT_SUCCESS,
                    },
                ],
            },
            {
                "Damage": 15,
                "Intro": DOUBT_INTRO,
                "Rounds": [
                    {
                        "Question": FRAUD_QUESTION,
                        "Options": FRAUD_OPTIONS,
                        "Answer": "1",
                        "Hint": FRAUD_HINT,
                        "Success": DOUBT_SUCCESS,
                    },
                ],
            },
        ],
    }
