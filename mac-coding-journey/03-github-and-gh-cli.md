[← Previous](./02-homebrew-and-ohmyzsh.md) | [🏠 Home](./README.md) | [Next →](./04-antigravity-setup.md)

---

# 03 — Set Up GitHub & `gh auth login`

Imagine playing a huge video game with NO save button. One wrong jump and poof — progress gone!

Coders solve that problem with two tools that work together:
- **Git** lives on your Mac. It creates **save slots** (called *commits*) for your code so you can experiment freely and rewind anytime.
- **GitHub** lives in the cloud (on the internet). It's a safe backup for your save slots **and** a place to share cool projects later.

---

> [!IMPORTANT]
> **🤝 Parent / Guardian Check-In**
> GitHub's Terms of Service require account holders to be **13 or older**. For a 12-year-old, please ask a parent or guardian to help set up and supervise the GitHub account!
>
> **Privacy tip:** Pick a fun, creative **username** (like `starlight-coder` or `pixel-panda-dev`) instead of your full real name, birth year, or school name.

---

## Step 1: Create (or Sign In to) Your GitHub Account

1. Go to [https://github.com](https://github.com) and click **Sign up** (with a parent or guardian helping!).
2. Choose a privacy-friendly username and a strong password (save it in your Mac's Passwords app or a family password manager).
3. Verify the email address to finish activating the account.

> [!TIP]
> **Extra privacy superpower:** On GitHub, go to **Settings → Emails** and check **"Keep my email addresses private"**. GitHub gives you a special safe email address (like `123456+username@users.noreply.github.com`) so your real email never appears in your code history!

---

## Step 2: Tell Git Who You Are

Back in Terminal, let Git know the name/handle and email to stamp on your save slots (commits). Replace the example text inside the quotes with your own:

```zsh
git config --global user.name "Your Name or Handle"
git config --global user.email "your-email@example.com"
git config --global init.defaultBranch main
```

What does that third line do? It names your main timeline **`main`** (the modern standard on GitHub).

You can verify your settings anytime with:

```zsh
git config --global --list
```

---

## Step 3: Log In with `gh auth login`

Remember **`gh`** (the GitHub CLI) that we installed in Chapter 02? It connects your Terminal directly to GitHub so you don't have to mess with complicated passwords or tokens!

Run this command:

```zsh
gh auth login
```

It will ask you **4 short questions**. Use your arrow keys and **`Return`** to pick these exact recommended choices:

1. **Where do you use GitHub?**
   → Pick **`GitHub.com`**
2. **What is your preferred protocol for Git operations on this host?**
   → Pick **`HTTPS`**
3. **Authenticate Git with your GitHub credentials?**
   → Type **`Y`** (Yes)
4. **How would you like to authenticate GitHub CLI?**
   → Pick **`Login with a web browser`**
5. Terminal will show an **8-character one-time code** (like `ABCD-1234`).
   - Copy or remember that code!
   - Press **`Return`** to open your web browser.
   - Paste the code into GitHub, click **Continue**, and click **Authorize github**.

### Check that you're logged in!

```zsh
gh auth status
```

Look for a green checkmark saying **`Logged in to github.com account ...`**. Nailed it!

---

## Step 4: Your First Project Push Test!

Let's test your Git + GitHub setup by creating a tiny **private** practice repo (only you can see it!).

Run these commands one step at a time:

```zsh
mkdir -p ~/coding/hello-github
cd ~/coding/hello-github
echo "# My First GitHub Repo" > README.md
echo "print('Hello from GitHub!')" > hello.py
python3 hello.py
```

You should see `Hello from GitHub!` printed out!

Now turn this folder into a Git repo and save your first checkpoint:

```zsh
git init
git add .
git commit -m "My very first commit!"
```

And send it safely to a **private** repo on GitHub with one magic `gh` command:

```zsh
gh repo create hello-github --private --source=. --push
```

> [!TIP]
> Notice `--private`! That means your project is safely backed up in the cloud, **but hidden from the public internet**. Later, when you build a cool website or game with a parent/mentor check, you can choose to make a repo public if you want!

Open your new repo in your browser to admire your work:

```zsh
gh repo view --web
```

---

## The Everyday 4-Command Git Loop

Whenever you work on a project and want to save your progress to GitHub, you'll use these exact 4 commands over and over:

| Command | What it does |
| :--- | :--- |
| `git status` | Shows which files changed since your last save |
| `git add .` | Picks up your changes to put them in the next save slot |
| `git commit -m "short note"` | Creates the save slot with a label describing what you changed |
| `git push` | Uploads your new save slot to GitHub |

---

[← Previous](./02-homebrew-and-ohmyzsh.md) | [🏠 Home](./README.md) | [Next → Chapter 04: Install Antigravity CLI & UI](./04-antigravity-setup.md)
