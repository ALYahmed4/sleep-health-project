

Every command below comes from the course slides (Version Control and Team Collaboration).
Run them in the VS Code terminal: **Terminal > New Terminal** (it opens inside your project folder).

---

## Part A: One-time setup

### 1. Install Git
Download it from https://git-scm.com, then check it worked:
```bash
git --version
```

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```
Use the same email as your GitHub account.

---


### 3. Create an empty repository on GitHub
1. Log in at https://github.com
2. Click **+** (top right) > **New repository**
3. Name it `sleep-health-project`
4. Leave it **empty**: do NOT tick "Add a README", ".gitignore" or "license"
5. Click **Create repository** and copy the URL, for example
   `https://github.com/YOUR-USERNAME/sleep-health-project.git`

### 4. Turn the folder into a Git repository and make the first commit
Open the folder in VS Code (**File > Open Folder** > `sleep-health-project`), open the terminal, then:
```bash
git init
git status
git add .
git commit -m "chore: initial project setup with dataset and scripts"
```

### 5. Connect it to GitHub and push
```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/sleep-health-project.git
git push -u origin main
```
Replace the URL with yours. GitHub may ask you to sign in the first time.
Refresh your GitHub page: your files are there.

Check the link any time with:
```bash
git remote -v
```

> The first commit goes to `main` only because the repo is empty. From now on,
> follow the golden rule: **never commit directly to main**.

---

```bash
git pull origin main
```

```bash
git checkout -b feature/data-cleaning
```
Other names: `feature/charts`, `bugfix/bmi-labels`, `docs/readme`.

```bash
git status
git add src/clean.py          # one file
git add .                     # or all files
git commit -m "feat: merge Normal Weight into Normal and split blood pressure"
```
Bad: `git commit -m "update"`
Good: `git commit -m "fix: resolve wrong BMI label count"`

```bash
git push origin feature/data-cleaning
```
(First push of a new branch: `git push -u origin feature/data-cleaning`)

Open your repo on GitHub, click **Compare & pull request**, describe what you did, click **Create pull request**.

A teammate reviews, approves, and clicks **Merge pull request**. Then update your computer:
```bash
git checkout main
git pull origin main
```

---

If Git reports a conflict:
1. Open the conflicted file in VS Code
2. Find the markers `<<<<<<<`, `=======`, `>>>>>>>`
3. Talk to your teammate, keep the correct code, delete the marker lines
4. Then:
```bash
git add .
git commit -m "fix: resolve merge conflict in clean.py"
git push origin your-branch-name
```

---

```bash
git clone https://github.com/THEIR-USERNAME/sleep-health-project.git
```

1. `.gitignore` from day one (already included)
2. Meaningful commit messages
3. A strong `README.md` (already included)
4. Track tasks with GitHub Issues and Projects (To Do / In Progress / Done)
5. Commit often, push daily
