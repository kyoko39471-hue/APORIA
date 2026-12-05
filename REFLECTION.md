# Reflection

Before coming to BCIT, I had built five web apps with AI's help. I had both
positive and negative experiences. In one particularly frustrating case, the
AI-generated codebase became so messy that I eventually abandoned the project
and rebuilt the entire application from scratch. That experience shaped my
strategy for using AI in APORIA:

- **First**, I planned the entire storyline, file structure, and function
  structure before asking AI to write any code. The project started on November
  9, but I didn't implement my first function until November 23.
- **Second**, and most importantly, I created a detailed flowchart, not as an
  assignment but to guide my own work. I also used AI during this stage to
  think through the game design and overall structure.
- **Third**, I switched tools. On large projects, copying files into a
  web-based chatbot for debugging often leads to misunderstandings, bugs, and
  unintended changes to the file structure. This time, I used Claude's
  command-line interface (CLI), allowing AI to work directly with the project
  files and consider the wider codebase.

### Where AI Helped Me the Most

AI helped me most by identifying contradictions in my storyline and flaws in my
architecture. For example, Claude helped me realize that separate `main` and
`game` modules were unnecessary. One of its most useful suggestions was to
create a dedicated `story.py` module to store all game text as constants,
establishing a single source of truth. After writing the complete storyline in
Markdown, I used AI to transfer my exact wording into this module.

AI also helped me improve the gameplay by introducing variables such as
Clarity. Originally, players would die after three wrong answers in a room.
Clarity increased this to approximately five mistakes. However, I'm still not
entirely satisfied with this mechanic because its effect is not clearly
communicated to players and may cause confusion. I ran out of time to improve
it, but this illustrates that AI can provide solutions without necessarily
providing the best solutions.

### Where AI Fell Short

AI's ideas were often generic and lacked the intuition of someone with
specialized knowledge, especially when it came to storyline design. It was
particularly weak at generating philosophical content. Thus, I wrote almost all
of the game content myself.

Implementation, however, went very well because of my preparation. With the
storyline, architecture, and flowcharts already established, AI had clear
instructions and boundaries to follow. It did suggest functions I hadn't
explicitly requested, such as `make_challenges()` and `make_doubts()`. This was
a little surprising, but effective.

### How I Verified AI-Generated Code

Before trusting AI-generated code, I used two approaches. First, I wrote
detailed docstrings defining each function's purpose, parameters,
preconditions, and postconditions before asking AI to implement it. This gave
me a clear specification against which to evaluate the code. Second, I asked AI
to generate unit tests. Sometimes, I also used ChatGPT to independently create
tests for code written by Claude. I then ran the tests myself and examined the
results rather than relying solely on AI's explanations.

### What I Would Do Differently Next Time

If I started this project again, I would create the flowcharts even earlier and
use them as the guiding structure from the beginning, rather than developing
them intermittently throughout the project.

### What I Learned

My previous experiences and this project taught me that short, vague prompts
can undermine an entire development process. More importantly, I learned to
resist using AI too early, too casually, or too quickly.

The most important work happens before implementation: understanding the
problem, developing the design, defining the architecture, and ensuring all the
components form a coherent system. AI can be an extremely effective
implementation partner, but it cannot replace human judgment and responsibility
for those fundamental decisions.