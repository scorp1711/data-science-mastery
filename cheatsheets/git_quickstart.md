# Git & GitHub — 10‑minute Quickstart

## 0) One-time setup
- Create a GitHub account (if you don’t have one).
- Install Git: https://git-scm.com/downloads

Open a terminal and configure your name/email once:
```
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## 1) Initialize a local repo
From the project folder:
```
git init
git add .
git commit -m "Day 1: core python refresher — scaffold and data"
```

## 2) Create a repo on GitHub
- Click **New repository** on GitHub
- Name it: `data-science-mastery`
- Keep it **empty** (no README), or if GitHub adds one, pull before pushing.

## 3) Connect and push
Replace YOUR-USERNAME below:
```
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/data-science-mastery.git
git push -u origin main
```

If you turned on 2FA, use a **personal access token** as the password for HTTPS pushes
(or set up SSH and use the SSH URL).

## 4) Typical daily workflow
```
# edit files ...
git status
git add <files>
git commit -m "Add min/max/mean + line plot for Day 1"
git push
```

## 5) Updating your README
- Keep a running list of weekly projects and screenshots.
- Add a short “What I learned” bullet list per week.
