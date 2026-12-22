[← Previous](./06-build-projects-and-vercel.md) | [🏠 Home](./README.md)

---

# 07 — Quick Cheat Sheet & Troubleshooting

Bookmark this page! You don't need to memorize every command — even professional developers look stuff up every single day.

---

## Terminal & Zsh Cheat Sheet

| Command / Key | What it does |
| :--- | :--- |
| `pwd` | Print the folder you're currently in |
| `ls` | List files and folders here |
| `ls -la` | List *everything*, including hidden files (like `.zshrc`) |
| `cd foldername` | Move into a folder |
| `cd ..` | Go back up one folder |
| `cd ~` | Jump straight to your home folder |
| `mkdir name` | Create a new folder |
| `touch file.py` | Create a new empty file |
| `cat file.py` | Print a file's contents in Terminal |
| `clear` | Clear the Terminal screen (doesn't delete anything) |
| `open .` | Open the current folder in Mac Finder |
| `open index.html` | Open an HTML file in your web browser |
| `open -e ~/.zshrc` | Edit your Zsh config file in TextEdit |
| `source ~/.zshrc` | Reload your Zsh config after editing it |
| `Tab` | Autocomplete file/folder names |
| `↑` / `↓` | Cycle through previous commands |
| `Control + C` | Safely stop a running command or local server |

---

## Homebrew Cheat Sheet

| Command | What it does |
| :--- | :--- |
| `brew --version` | Check that Homebrew is installed |
| `brew install <name>` | Install a new tool (e.g., `brew install python`) |
| `brew search <name>` | Search for a package |
| `brew update && brew upgrade` | Update Homebrew and your installed tools |
| `brew list` | See everything you installed with Homebrew |

---

## Git & GitHub (`gh`) Cheat Sheet

| Command | What it does |
| :--- | :--- |
| `git status` | Check which files changed |
| `git add .` | Stage all changes for the next save slot |
| `git commit -m "message"` | Save a snapshot with a short description |
| `git push` | Upload your commits to GitHub |
| `git pull` | Download the latest commits from GitHub |
| `git log --oneline` | See a neat list of your past saves |
| `gh auth login` | Log in to GitHub from Terminal |
| `gh auth status` | Verify which GitHub account is signed in |
| `gh repo create name --private --source=. --push` | Create a private GitHub repo and push your folder |
| `gh repo view --web` | Open the current project's GitHub page in your browser |

---

## Antigravity (`agy`) Cheat Sheet

| Command / Key | What it does |
| :--- | :--- |
| `agy` | Start Antigravity CLI in the current folder |
| `agy --version` | Check your installed `agy` version |
| `/help` | Open interactive help & shortcuts |
| `/plan` | Ask for a step-by-step plan before edits |
| `/compact` | Summarize a long conversation to keep it speedy |
| `/learn` | Save a helpful preference or rule for future sessions |
| `/exit` (or `Control + D` twice) | Exit Antigravity CLI |
| `@` | Mention/attach a file or folder in your prompt |

---

## Common Hiccups & Quick Fixes

### 1. `zsh: command not found: brew`
Usually happens on Apple Silicon Macs (M1–M4) when Zsh doesn't know where Homebrew lives yet. Run:

```zsh
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
brew --version
```

### 2. `zsh: command not found: agy`
Zsh needs `~/.local/bin` in your `PATH`. Run *(make sure to use `$HOME`, not `~`!)*:

```zsh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
agy --version
```

### 3. Typing my password in Terminal shows NOTHING!
That's totally normal! Terminal hides password typing (no dots, no stars) for security. Just type your Mac password carefully and hit **`Return`**.

### 4. `xcrun: error: invalid active developer path`
Apple's Command Line Tools are missing or need a refresh after a macOS update. Run:

```zsh
xcode-select --install
```

Click **Install** in the popup window and wait for it to finish.

### 5. `git push` says `Authentication failed` or `Permission denied`
Reconnect `gh` to GitHub:

```zsh
gh auth status
```

If it says you're not logged in (or something looks broken), run:

```zsh
gh auth login
```

and follow the browser steps from [Chapter 03](./03-github-and-gh-cli.md).

### 6. Help! I'm trapped in a weird screen with `~` lines or `(END)`!
- If you see **`(END)`** at the bottom: just press **`q`** to quit the viewer!
- If you got dropped into **`vim`** (a wall of `~` symbols): press **`Esc`**, type **`:q!`**, and press **`Return`** to escape safely without saving!
- If a program is stuck running: press **`Control + C`**.

### 7. Something else broke!
You have a secret superpower now: **paste the exact error message into `agy`** and ask:

```text
I got this error message in Terminal on my Mac. Can you explain what it means in plain English and tell me the safest way to fix it?

[paste error message here]
```

---

[← Previous](./06-build-projects-and-vercel.md) | [🏠 Home](./README.md)
