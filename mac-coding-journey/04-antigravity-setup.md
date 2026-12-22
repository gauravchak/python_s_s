[← Previous](./03-github-and-gh-cli.md) | [🏠 Home](./README.md) | [Next →](./05-learning-python-with-agy.md)

---

# 04 — Install Antigravity CLI (`agy`) & Antigravity UI

Now for the super exciting part: setting up **Google Antigravity** — your AI coding coach and pair-programmer!

Antigravity can explain tricky concepts, quiz you on Python, help debug typos, and collaborate with you to build real websites and games. You can use it in **two different ways** (and they share your same Google Account!):

1. **Antigravity CLI (`agy`)** — lives right inside your Terminal. Super fast, lightweight, and distraction-free.
2. **Antigravity UI** (download from [antigravity.google](https://antigravity.google)) — visual desktop apps for when you want buttons, sidebars, and file previews:
   - **Antigravity App:** A clean standalone desktop app with a project sidebar, chat canvas, drag-and-drop images/files, and visual previews.
   - **Antigravity IDE:** A full AI-first code editor (built on VS Code) where you edit code side-by-side with inline edits (`Command + I`), smart autocomplete (`Tab`), and a chat sidebar.

---

> [!NOTE]
> **🤝 Parent / Guardian Check-In**
> Antigravity signs in using a Google Account (**Continue with Google**). If you use a supervised Google Account (like Google Family Link), ask a parent or guardian to help with sign-in.

---

## Part A: Install Antigravity CLI (`agy`)

### Step 1: Run the official installer

Open Terminal and run:

```zsh
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

This installs the `agy` command into `~/.local/bin/agy`.

### Step 2: Check if `agy` is ready (and fix `PATH` if needed)

```zsh
agy --version
```

- **If it prints a version number:** Woo! Skip straight to Step 3.
- **If it says `zsh: command not found: agy`:** Just add `~/.local/bin` to your `PATH` in `~/.zshrc` and reload:

```zsh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
agy --version
```

*(Notice we used **`$HOME`**, not `~`, inside the double quotes! In Zsh, double quotes keep `~` from expanding, while `$HOME` always expands cleanly to your home folder.)*

### Step 3: Always start inside a project folder!

Here is a great pro habit: **before** you launch `agy`, `cd` into the folder for the project you're working on. That keeps things organized and safe!

Let's make a practice folder and launch `agy`:

```zsh
mkdir -p ~/coding/python-practice
cd ~/coding/python-practice
agy
```

### Step 4: First-time sign-in & quick tour

On your very first run, `agy` will guide you through:
1. Choosing a **color scheme / theme** (pick whichever looks coolest to you!)
2. Signing in with **Continue with Google** (your browser opens so you can log in safely)
3. Confirming you trust your `python-practice` folder

Try typing a quick hello message like:
```text
Hi! I'm 12 and just set up my Mac for coding. Say hi and give me one fun fact about Python!
```

When you're ready to quit `agy`, type **`/exit`** and press **`Return`** (or press **`Control + D`** twice).

---

## Part B: Install Antigravity UI (App or IDE)

Prefer clicking around with a mouse, seeing files side-by-side, and dragging in screenshots? Grab the desktop UI too!

1. Visit **[https://antigravity.google](https://antigravity.google)** in your browser.
2. Download the **Antigravity App** (or the **Antigravity IDE** if you want a full code editor right away).
   - If asked which Mac chip you have, newer Macs (M1, M2, M3, M4) use **Apple Silicon**. *(You can check anytime by clicking the **Apple menu (top-left corner) → About This Mac**.)*
3. Open the downloaded file and drag the app icon into your **Applications** folder.
4. Launch it from Applications (or Spotlight with `Command + Space`) and sign in with the **same Google Account**.
5. Open your **`~/coding/python-practice`** folder as your project/workspace!

### Handy Antigravity Commands & Features

Inside `agy` (CLI) or the Antigravity App, typing **`/`** opens a menu of helpful slash commands:

| Command / Feature | What it does |
| :--- | :--- |
| `/help` | Shows help and keyboard shortcuts |
| `/plan` | Asks Antigravity to make a step-by-step plan *before* changing any files |
| `/compact` | Summarizes a long conversation so it stays fresh and speedy |
| `/learn` | Turns a preference or fix you liked into a saved rule for future chats |
| `@` mention | Type `@` to attach a specific file or folder directly to your question |
| **Terminal Sandbox** | A safety setting that keeps commands nicely contained inside your workspace — **keep it ON!** |

---

## Part C: 3 Golden Rules for Learning with AI

Having an AI coach is awesome — *if* you use it to grow your own brain!

1. **Treat `agy` as a coach, not a shortcut.** Don't just ask *"give me the answer."* Say *"give me a hint first!"*
2. **Always ask *why*.** If `agy` writes a line of code that looks mysterious, ask: *"Can you explain line 5 like I'm 12?"*
3. **Type and run code yourself.** Your brain remembers code 10× better when your own fingers type it and you hit **Run** to see what happens!

---

[← Previous](./03-github-and-gh-cli.md) | [🏠 Home](./README.md) | [Next → Chapter 05: Learning Python Basics with `agy`](./05-learning-python-with-agy.md)
