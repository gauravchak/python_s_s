[← Previous](./04-antigravity-setup.md) | [🏠 Home](./README.md) | [Next →](./06-build-projects-and-vercel.md)

---

# 05 — Learn Programming Basics with `agy`

Ready to start **actually coding**? Instead of reading a boring textbook, you're going to turn `agy` into your personal **interactive Python tutor & quiz master**!

## First: Open a Fresh Learning Folder

In Terminal, create a home for your Python lessons and start `agy`:

```zsh
mkdir -p ~/coding/python-quest
cd ~/coding/python-quest
agy
```

*(Tip: Open a second Terminal tab with **`Command + T`** inside `~/coding/python-quest` so you can run your Python scripts with `python3 filename.py` right alongside your tutor!)*

---

## The Master Tutor Prompt (Copy & Paste!)

Paste this into `agy` when you start a lesson session:

```text
You are my patient, encouraging Python coding coach. I am 12 years old and just learning programming on my new Mac.

Please follow these rules for our whole session:
1. Teach ONE small concept at a time using fun, everyday analogies (games, sports, snacks, books, etc.).
2. Keep explanations short and clear — no huge walls of text!
3. After explaining a concept, give me ONE mini coding challenge to write myself in a `.py` file in this folder. Wait for me to try it and run it with `python3`.
4. NEVER give away the full solution right away! If I get stuck:
   - First give me Hint 1 (a small nudge).
   - If I'm still stuck, give me Hint 2 (the structure or steps in plain English).
   - Only show the full answer if I specifically ask for it.
5. After I finish the challenge, give me a fun 3-question quiz:
   - Q1: Multiple choice
   - Q2: "Predict the output" of a tiny code snippet
   - Q3: "Spot the bug" in a broken snippet
6. Keep track of my XP, completed topics, and badges in a file called `progress.md`!

First, ask me what topic I'd like to start with (or recommend Level 1) and give me a warm welcome!
```

> [!TIP]
> **Save your coach's memory!** After your tutor behaves the way you like, type **`/learn`** inside `agy` and ask it to save your coaching style as a workspace rule in `python-quest`. That way, next time you open `agy` in this folder, it already remembers how to coach you!

---

## Copy-Paste Starter Prompts by Level

Once your tutor is running, pick any mission below and paste the prompt!

### Level 1: Variables, Loops & Functions (Warm-Up)

```text
Let's do Level 1: Python variables, `for`/`while` loops, `if`/`else`, and writing simple functions.
Teach me with short examples, then challenge me to write a fun "guess my secret number" or "snack budget checker" program in `level1.py`, and finish with a 3-question quiz!
```

### Level 2: Python Lists & Linear Search

```text
Let's do Level 2: Python Lists!
Please teach me:
- Indexing (why Python starts counting at 0!) and negative indexing (`-1`)
- Slicing (`my_list[1:4]`)
- Adding/changing items (`.append()`) and looping through a list
- Finding the biggest/smallest item and doing a linear search (checking one by one)

Give me a mini challenge in `level2_lists.py` (maybe using a list of games, songs, or scores), and end with a 3-question quiz!
```

### Level 3: Binary Search (The Guessing Superpower!)

```text
Let's do Level 3: Binary Search!
Explain why Binary Search only works on a SORTED list, and show me why it can find 1 number out of 1,000,000 in at most 20 guesses!
Walk me through `low`, `high`, and `mid` visually using a tiny example list, then challenge me to code `binary_search(nums, target)` in `level3_binary_search.py` (without peeking at the answer!), and quiz me at the end.
```

### Level 4: Sorting Algorithms

```text
Let's do Level 4: Sorting Algorithms!
Let's explore step-by-step how computers put messy lists in order:
1. Bubble Sort (comparing neighbors and swapping)
2. Selection Sort (finding the smallest and moving it to the front)
3. A high-level, visual taste of Merge Sort (splitting and merging sorted halves!)
4. Python's built-in `sorted()` and `.sort()`

Trace a small list like `[5, 2, 8, 1, 3]` with me step by step, give me a hands-on challenge in `level4_sorting.py`, and finish with a 3-question quiz!
```

### Level 5: Debugging & Mini Tests (`assert`)

```text
Let's do Level 5: Becoming a Bug Detective!
Teach me how to read Python error messages (tracebacks) without panicking, how to use `print()` to spy on variables, and how to write automatic mini-tests using `assert`.
Create a file called `buggy_code.py` with 3 sneaky bugs for me to hunt down and fix myself!
```

### Bonus: Rapid-Fire Quiz Mode!

Ready to test what you remember before starting a project? Try this:

```text
Quiz me! Give me a 5-question rapid-fire quiz mixing Python lists, indexing, binary search, sorting, and spotting bugs.
Ask ONE question at a time, wait for my answer, tell me why I was right or gently explain if I missed it, and give me my final score + a fun rank title at the end!
```

---

## Extra Practice in This Repository

Whenever you want more puzzles to try on your own (or ask `agy` to explain!), check out these folders right inside this repository:

- [l0_search_num_in_list](../l0_search_num_in_list) — searching for a number in a list
- [l5_functions](../l5_functions) — practicing Python functions
- [l8_max](../l8_max) — finding the maximum value
- [l9_indexing_1](../l9_indexing_1) — list indexing puzzles
- [merge_two_lists](../merge_two_lists) — merging two sorted lists (super useful for Merge Sort!)

---

[← Previous](./04-antigravity-setup.md) | [🏠 Home](./README.md) | [Next → Chapter 06: Build Projects & Vercel](./06-build-projects-and-vercel.md)
