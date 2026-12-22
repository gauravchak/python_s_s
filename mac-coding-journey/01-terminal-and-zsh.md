[🏠 Home](./README.md) | [Next →](./02-homebrew-and-ohmyzsh.md)

---

# 01 — Meet Your Mac Terminal & Zsh

Before we install any fancy tools, let's meet the coolest app already built into your Mac: **Terminal**.

Usually you click icons with your mouse to open apps and folders. **Terminal** lets you talk to your Mac by typing short text commands instead. It's faster, super powerful, and makes you feel a little bit like a movie hacker.

And what language does Terminal speak? On every modern Mac, it speaks **Zsh** (pronounced *"Z-shell"*). Think of Terminal as the **window** and Zsh as the **brain** inside that listens to your commands and runs them.

---

## Step 1: Open Terminal

1. Press **`Command (⌘) + Space`** on your keyboard to open Spotlight Search.
2. Type **`Terminal`**.
3. Press **`Return`**.

A little text window will pop up with a line ending in `%` — that's your prompt waiting for a command!

> [!TIP]
> **Make it comfy!**
> - **Keep it in your Dock:** Right-click (or two-finger tap) the Terminal icon in your Dock → **Options** → **Keep in Dock**.
> - **Zoom in:** Press **`Command (⌘) + +`** (plus) a couple of times so the text is nice and easy to read.

---

## Step 2: Check That You're Using Zsh

Type this command and press **`Return`**:

```zsh
echo $SHELL
```

You should see:

```text
/bin/zsh
```

Awesome! That confirms your Mac is already using Zsh. (`echo` just means "print this out on the screen," and `$SHELL` is a built-in label storing your shell name.)

---

## Step 3: Your First Mini-Playground (7 Essential Commands)

Let's try moving around and creating a special **`coding`** folder where all your future projects will live! Type these one at a time and press **`Return`** after each line.

1. **Where am I?** (`pwd` = *print working directory*)
   ```zsh
   pwd
   ```
   You'll see something like `/Users/yourname`. That's your **home folder**.

2. **What's inside this folder?** (`ls` = *list*)
   ```zsh
   ls
   ```
   You'll see folders like `Desktop`, `Documents`, and `Downloads`.

3. **Make a new folder called `coding`:** (`mkdir` = *make directory*)
   ```zsh
   mkdir ~/coding
   ```
   *(The `~` symbol is a super handy shortcut that always means "my home folder.")*

4. **Go inside your new `coding` folder:** (`cd` = *change directory*)
   ```zsh
   cd ~/coding
   ```
   Notice how the folder name in your prompt changes to `coding`!

5. **Create a file, write inside it, and read it:**
   ```zsh
   touch hello.txt
   echo "Hello, coder!" > hello.txt
   cat hello.txt
   ```
   - `touch` creates an empty file named `hello.txt`.
   - `echo "..." > hello.txt` writes that message into the file.
   - `cat` prints the file's contents right back to you!

6. **Go back up one folder:**
   ```zsh
   cd ..
   ```
   *(Two dots `..` always mean "the parent folder above this one.")*

7. **Tidy up the screen:**
   ```zsh
   clear
   ```
   This doesn't delete anything — it just scrolls your screen clean!

---

## Step 4: 3 Magic Terminal Shortcuts

Memorize just these three — they will save you SO much typing:

- **`Tab` (Autocomplete):** Start typing a folder or file name (like `cd cod`) and press **`Tab`**. Zsh finishes the name for you!
- **`Up Arrow` (`↑`) (Command History):** Press the Up Arrow to bring back the commands you just ran so you don't have to retype them.
- **`Control + C` (Emergency Stop):** If a command gets stuck or you accidentally started something you didn't mean to, press **`Control + C`** to safely cancel it. *(Note: that's the `control` key, not `command`!)*

---

## Step 5: Install Apple's Xcode Command Line Tools

Before we install coding apps like Homebrew, Python, and Git, your Mac needs Apple's free starter pack of behind-the-scenes builder tools.

> [!NOTE]
> **🤝 Quick parent/mentor note:** You might see a macOS popup asking to install software. Click **Install** and accept the license agreement — it's an official tool straight from Apple.

Run this command:

```zsh
xcode-select --install
```

1. A popup window will ask: *"The `xcode-select` command requires the command line developer tools. Would you like to install the tools now?"*
2. Click **Install**, then **Agree**.
3. Wait a few minutes for the download bar to finish (it can take 3–10 minutes depending on your Wi-Fi).

### Check that it worked!

When the installer finishes, run:

```zsh
xcode-select -p
```

If it prints something like:

```text
/Library/Developer/CommandLineTools
```

...then you're ready!

> [!TIP]
> If `xcode-select --install` says *"command line tools are already installed"*, that just means your Mac already has them — celebrate and skip ahead!

---

## What You Just Learned

- How to open Terminal and confirm you're using **Zsh**
- How to check your location (`pwd`), list files (`ls`), create folders (`mkdir`), move around (`cd`), create/read files (`touch`, `echo`, `cat`), and clear the screen (`clear`)
- Three time-saving shortcuts (`Tab`, `↑`, `Control + C`)
- How to install Apple's Command Line Tools

---

[🏠 Home](./README.md) | [Next → Chapter 02: Homebrew, Python & Oh My Zsh](./02-homebrew-and-ohmyzsh.md)
