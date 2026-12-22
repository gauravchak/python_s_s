[← Previous](./05-learning-python-with-agy.md) | [🏠 Home](./README.md) | [Next →](./07-cheatsheet-and-troubleshooting.md)

---

# 06 — Build & Share Real Projects (Website, Game & Vercel)

Learning loops and lists is awesome — and now you get to **build real things you can actually click, play, and share!**

---

## Project 1: Your Own Interactive Website

Every website in the world is made from three friendly teammates. Imagine building a house:
- **HTML** is the **walls & rooms** (text, headings, buttons, images)
- **CSS** is the **paint, lights & furniture** (colors, fonts, layout, animations)
- **JavaScript (JS)** is the **electricity** (buttons that do stuff, dark mode switches, quizzes, scores!)

### Step 1: Make a folder & launch `agy`

```zsh
mkdir -p ~/coding/my-website
cd ~/coding/my-website
agy
```

### Step 2: Plan and build it with `agy`

Try typing **`/plan`** first, or paste this prompt (pick whatever topic you love!):

```text
/plan Let's build a fun, colorful single-page website about my favorite topic: [cats / astronomy / graphic novels / baking / soccer — pick yours!].

Requirements:
- Keep it simple with just `index.html`, `style.css`, and `script.js`.
- Do NOT put any private personal info (no full name, school, address, or phone number).
- Include: a fun hero title, 3 interactive cards with cool facts, a Dark/Light theme toggle button, and a mini trivia quiz!
- Make it look great on both a Mac laptop and a phone.
- After building it, give me a tiny tour explaining which file does what so I can edit colors and text myself!
```

### Step 3: Preview your website on your Mac!

Open a second Terminal tab inside `~/coding/my-website` and run either:

- **Quickest way:**
  ```zsh
  open index.html
  ```
- **Local web server way** (even better for JavaScript projects!):
  ```zsh
  python3 -m http.server 8000
  ```
  Then open **[http://localhost:8000](http://localhost:8000)** in your browser! *(Press **`Control + C`** in Terminal when you want to stop the server.)*

### Fun ideas to upgrade your site

Ask `agy` one idea at a time:
- *"Change the color palette to cozy sunset colors and explain which CSS lines control it."*
- *"Add a button that shows a random fun fact from a JavaScript list!"*
- *"Add a confetti burst animation when someone gets the trivia quiz right."*

---

## Project 2: Build a Playable Browser Game!

Want to build something your friends and family can actually play? Pick one idea:
- **Catch the Falling Stars** (move a basket with arrow keys!)
- **Memory Card Flip** (match emoji pairs before time runs out)
- **Maze Escape** (dodge walls and grab the golden key)
- **Reaction Speed Tester** (click the glowing button as fast as you can)
- **Choose-Your-Own-Adventure Story** (branching choices with multiple endings!)

Create a fresh folder:

```zsh
mkdir -p ~/coding/my-game
cd ~/coding/my-game
agy
```

Then try a prompt like this:

```text
Help me build a playable browser game called "Catch the Falling Stars" using just `index.html`, `style.css`, and `script.js`.

- Move the basket left/right with Arrow keys (and buttons/touch if on a phone).
- Track score, high score (using `localStorage`), and 3 lives.
- Include a Start button and a Play Again button with a fun game-over screen.
- When it works, explain the "game loop" to me like I'm 12 and give me 3 ideas for features I could try coding myself (like bonus golden stars or faster levels!).
```

Preview it the same way with `open index.html` or `python3 -m http.server 8000`!

---

## Project 3: Put It Live on the Internet with Vercel!

Right now your site only lives on your Mac. **Vercel** is a free hosting platform that takes your project from GitHub and gives it a **real website link** (like `https://my-cool-stars.vercel.app`) that anyone you share it with can open!

> [!WARNING]
> **🤝 Pre-Publish Privacy Checklist (Check with a parent or mentor!)**
> Before making any repo **public** or publishing a live website, double-check that your project does **NOT** include:
> - Your full real name, birth date, or personal photos
> - Your home address, phone number, email address, or school name
> - Any passwords, API keys, or secret tokens

### Path A (Recommended): GitHub + Vercel Dashboard

1. **Push your project to GitHub** (from inside `~/coding/my-website`):
   ```zsh
   git init
   git add .
   git commit -m "First version of my website!"
   gh repo create my-website --public --source=. --push
   ```
   *(If you prefer to keep the code repo private, you can still use `--private` — Vercel can deploy private repos too!)*

2. **Sign up / Log in to Vercel** (with parent/guardian help):
   - Go to **[https://vercel.com](https://vercel.com)** → click **Sign Up** → choose **Continue with GitHub**.
   - Approve connecting Vercel to your GitHub account.

3. **Deploy in 3 clicks:**
   - Click **Add New… → Project**.
   - Pick your `my-website` repo and click **Import**.
   - Leave the default settings as they are (it automatically detects plain HTML/CSS/JS!) and click **Deploy**.

4. **Magic bonus!** Every single time you edit your site later and run:
   ```zsh
   git add .
   git commit -m "Added a new feature!"
   git push
   ```
   Vercel automatically notices your new commit and **updates your live website** in seconds!

### Path B (Optional): Deploy Straight from Terminal

If you love Terminal, you can also use the Vercel CLI (we installed `node` and `npm` in Chapter 02!):

```zsh
npm install -g vercel
cd ~/coding/my-website
vercel
```

Follow the quick prompts (say yes to the defaults), and Vercel prints your live link right in Terminal!

---

## What to Explore Next!

You now have a full developer setup and know how to learn, build, and publish. Here are some awesome next adventures to try with `agy`:

- **Python Terminal Games:** Ask `agy` to help you build Hangman, Wordle, or a Rock-Paper-Scissors tournament in Python!
- **Generative Art with `turtle`:** Draw colorful spirals, stars, and fractal trees using Python's built-in `turtle` module.
- **Sorting Algorithm Visualizer (Mission 5 + Mission 6 Mashup!):** Ask `agy` to help you build a webpage that animates Bubble Sort and Merge Sort with colorful bars moving around!

---

[← Previous](./05-learning-python-with-agy.md) | [🏠 Home](./README.md) | [Next → Chapter 07: Cheat Sheet & Troubleshooting](./07-cheatsheet-and-troubleshooting.md)
