[← Previous](./01-terminal-and-zsh.md) | [🏠 Home](./README.md) | [Next →](./03-github-and-gh-cli.md)

---

# 02 — Install Homebrew, Python & Oh My Zsh

Now let's give your Terminal some superpowers! In this chapter we will install:

1. **Homebrew** — the "App Store for programmers"
2. **Core coding tools** — Python, Git, GitHub CLI (`gh`), and Node.js
3. **Oh My Zsh** — a fun, colorful upgrade for your Zsh prompt

---

## Part A: Install Homebrew

When programmers need a new tool on a Mac, they don't usually hunt around random websites downloading installers. They use **Homebrew** (`brew`), which safely downloads, installs, and updates tools with one short command.

> [!IMPORTANT]
> **🤝 Ask a parent or mentor if you need your Mac password!**
> While installing Homebrew, Terminal will ask for `Password:`.
> When you type your password in Terminal, **NOTHING will appear on screen** — no letters, no dots, no stars. It's not frozen! That's a classic Mac security feature. Just type your Mac login password carefully and press **`Return`**.

### Step 1: Run the Homebrew installer

Copy and paste this official command into Terminal and press **`Return`**:

```zsh
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

When it pauses and says `Press RETURN/ENTER to continue`, press **`Return`**. Wait a minute or two until you see `==> Installation successful!`.

### Step 2: Tell your Mac where to find `brew` (Setting your `PATH`)

Your **`PATH`** is like your Mac's list of folders to search when you type a command. On newer **Apple Silicon Macs (M1, M2, M3, M4)**, Homebrew lives in `/opt/homebrew/bin`, so we add one line to your `~/.zprofile` file to make sure Zsh always finds it!

*(Why `~/.zprofile`? Because in Part B, Oh My Zsh creates a fresh `~/.zshrc` file — keeping Homebrew in `~/.zprofile` means `brew` will keep working smoothly!)*

Run these two lines:

```zsh
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

> [!NOTE]
> **Using an older Intel Mac?** Homebrew installs into `/usr/local/bin` and usually works automatically without needing the `/opt/homebrew` line above.

### Step 3: Verify Homebrew works

```zsh
brew --version
```

You should see something like `Homebrew 4.x.x` (the exact number doesn't matter — newer is great!).

### Step 4: Install your core coding toolkit

Now watch how easy Homebrew makes installing **4 major developer tools** at once:

```zsh
brew install python git gh node
```

What did you just install?
- **`python`** — the awesome, beginner-friendly programming language we'll learn first
- **`git`** — saves checkpoints ("time machine" snapshots) of your code
- **`gh`** — the GitHub command-line helper that connects your Mac to GitHub
- **`node`** — runs JavaScript outside the browser and unlocks tools like Vercel later

Check that all four work:

```zsh
python3 --version
git --version
gh --version
node --version
```

Each one should print out a version number. Woohoo — you're officially stocked up!

---

## Part B: Customize Your Terminal with Oh My Zsh

Right now your Terminal prompt works great, but it's a little plain. **Oh My Zsh** is a super popular free add-on for Zsh that adds colors, helpful shortcuts, and cool visual clues (like showing which Git branch you're on!).

### Step 1: Install Oh My Zsh

Run this official command:

```zsh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

If it asks *"Do you want to change your default shell to zsh?"*, type **`Y`** and press **`Return`** (or it may skip that automatically since you're already on Zsh).

When it finishes, you'll see a colorful **oh my zsh** banner!

### Step 2: Double-check `brew` still works

```zsh
brew --version
```

Yep — still works!

### Step 3: Pick a fun theme!

Oh My Zsh comes with dozens of built-in themes. Here are a few awesome ones that look great **without** needing any special font downloads:

- **`robbyrussell`** — the clean, classic default (little green/red arrow)
- **`ys`** — shows your folder path, time, and Git info clearly
- **`avit`** — minimal, airy, and easy to read
- **`sunrise`** — warm colors and neat layout

To change your theme, open your Zsh settings file (`~/.zshrc`):

- **Easy way (Mac TextEdit app):**
  ```zsh
  open -e ~/.zshrc
  ```
- **Terminal way (`nano` editor):**
  ```zsh
  nano ~/.zshrc
  ```
  *(In `nano`, use arrow keys to move, press `Control + O` then `Return` to save, and `Control + X` to quit.)*

Find the line that looks like:

```zsh
ZSH_THEME="robbyrussell"
```

Change `"robbyrussell"` to another theme, for example:

```zsh
ZSH_THEME="ys"
```

Save the file, then tell Terminal to reload your new look:

```zsh
source ~/.zshrc
```

Instant makeover!

---

<details>
<summary><strong>Optional Level-Up: Ghost Text & Color Highlighting (click to expand)</strong></summary>

Want your Terminal to **guess commands in faint gray text as you type** AND **color valid commands green and typos red**? Add these two fan-favorite plugins!

1. Install them with Homebrew:
   ```zsh
   brew install zsh-autosuggestions zsh-syntax-highlighting
   ```

2. Add these two lines to the very bottom of your `~/.zshrc`:
   ```zsh
   echo 'source $(brew --prefix)/share/zsh-autosuggestions/zsh-autosuggestions.zsh' >> ~/.zshrc
   echo 'source $(brew --prefix)/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh' >> ~/.zshrc
   ```

3. Reload Terminal:
   ```zsh
   source ~/.zshrc
   ```

Try typing `pyth` and watch faint gray text appear — press the **Right Arrow (`→`)** to accept it!

</details>

---

## Checkpoint!

Before moving on, make sure all of these print version numbers:
- `brew --version`
- `python3 --version`
- `git --version`
- `gh --version`
- `node --version`

If any of them say `command not found`, jump over to [Chapter 07: Troubleshooting](./07-cheatsheet-and-troubleshooting.md) — it takes 30 seconds to fix!

---

[← Previous](./01-terminal-and-zsh.md) | [🏠 Home](./README.md) | [Next → Chapter 03: GitHub & `gh auth login`](./03-github-and-gh-cli.md)
