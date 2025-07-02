import os
import random
import subprocess
import datetime
from pathlib import Path

# ================= CONFIG ================= #
REPO_PATH = Path(__file__).resolve().parent   # Automatically uses the folder where this script is
GITHUB_URL = "git@github.com:Anikate001/ACTIVITY-PRODUCTION.git"
DAYS_BACK = 90          # Start small for testing
COMMITS_PER_DAY = (45, 50)
BRANCH = "main"        # Change to "master" if needed
DRY_RUN = False         # True = only test locally, False = push to GitHub
# ========================================== #

# File types by folder
FILE_TYPES = {
    "src": [".py", ".js"],
    "styles": [".css"],
    "config": [".json", ".yml"],
    "database": [".sql"],
    "docs": [".md"],
    "logs": [".txt"],
}

COMMIT_TYPES = ["feat", "fix", "docs", "style", "refactor", "chore", "test"]

# ---------- Content Generators ----------
def generate_content(ext):
    if ext == ".py":
        return f"def func_{random.randint(100,999)}():\n    return {random.randint(1,100)}\n"
    if ext == ".js":
        return f"function util{random.randint(100,999)}() {{ return {random.randint(1,100)}; }}\n"
    if ext == ".css":
        return f".class{random.randint(100,999)} {{ color: rgb({random.randint(0,255)}, {random.randint(0,255)}, {random.randint(0,255)}); }}\n"
    if ext == ".json":
        return f'{{"key{random.randint(1,100)}": "{random.choice(["true","false","on","off"])}"}}\n'
    if ext == ".yml":
        return f"setting_{random.randint(1,50)}: {random.choice(['yes','no','true','false'])}\n"
    if ext == ".sql":
        return f"CREATE TABLE table_{random.randint(100,999)} (id INT, value TEXT);\n"
    if ext == ".md":
        return f"# Note {random.randint(1,100)}\n\n- Random thought\n- Todo item\n"
    if ext == ".txt":
        return f"Log entry {datetime.datetime.now()}\n"
    return "content\n"

def random_commit_msg(ext):
    return f"{random.choice(COMMIT_TYPES)}: update {ext} file {random.randint(1,1000)}"

def git(cmd, cwd):
    return subprocess.run(["git"] + cmd, cwd=cwd, check=True)

# ---------- Main Bot ----------
def main():
    repo = REPO_PATH

    # Clone repo if empty
    if not (repo / ".git").exists():
        print("Cloning repo...")
        subprocess.run(["git", "clone", GITHUB_URL, str(repo)], check=True)

    os.chdir(repo)

    for day_offset in range(DAYS_BACK, 0, -1):
        date = datetime.datetime.now() - datetime.timedelta(days=day_offset)
        commits_today = random.randint(*COMMITS_PER_DAY)

        for _ in range(commits_today):
            folder, exts = random.choice(list(FILE_TYPES.items()))
            ext = random.choice(exts)
            (repo / folder).mkdir(parents=True, exist_ok=True)

            filename = repo / folder / f"file_{random.randint(1,500)}{ext}"
            with open(filename, "a", encoding="utf-8") as f:
                for _ in range(random.randint(1, 10)):
                    f.write(generate_content(ext))

            git(["add", "."], cwd=repo)
            msg = random_commit_msg(ext)
            commit_date = date + datetime.timedelta(
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            env = os.environ.copy()
            env["GIT_COMMITTER_DATE"] = commit_date.isoformat()
            subprocess.run(
                ["git", "commit", "-m", msg, "--date", commit_date.isoformat()],
                cwd=repo, check=True, env=env
            )

    if not DRY_RUN:
        print("Pushing to GitHub with --force...")
        git(["push", "origin", BRANCH, "--force"], cwd=repo)
    else:
        print("DRY_RUN=True, skipping push. Check your local commits.")

if __name__ == "__main__":
    main()
