import os
import random
import subprocess
import datetime
import json
from pathlib import Path
import textwrap

# ================= CONFIG ================= #
REPO_PATH = Path(__file__).resolve().parent
ACTIVE_RATIO = 0.70 # 70% coverage for 2024 and 2025
COMMITS_PER_DAY = (1, 10)
BRANCH = "main"

# 7 new distinct ML projects
PROJECTS = [
    "gen_ai_sandbox",
    "time_series_forecaster",
    "autonomous_agent_core",
    "federated_learning_sim",
    "recommender_system_api",
    "graph_neural_networks",
    "ml_feature_store"
]

COMMIT_TYPES = ["feat", "fix", "docs", "style", "refactor", "chore", "perf", "test", "build"]

# Start and End Dates
START_DATE = datetime.datetime(2024, 1, 1)
END_DATE = datetime.datetime(2025, 12, 31)

def generate_ipynb(project):
    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [f"# {project.replace('_', ' ').title()}\\n", "This notebook contains exploratory data analysis and model training experiments."]
            },
            {
                "cell_type": "code",
                "execution_count": random.randint(1, 50),
                "metadata": {},
                "outputs": [],
                "source": [
                    "import pandas as pd\\n",
                    "import numpy as np\\n",
                    f"# Running data pipeline for {project}\\n",
                    "print('Environment ready.')"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    return json.dumps(notebook, indent=1)

def generate_gitignore():
    return textwrap.dedent("""\
    # Byte-compiled / optimized / DLL files
    __pycache__/
    *.py[cod]
    *$py.class
    
    # Environments
    .env
    .venv
    env/
    venv/
    
    # Jupyter Notebook
    .ipynb_checkpoints
    """)

def generate_env():
    return f"MODEL_API_KEY=sk-test-{random.randint(10000, 99999)}\\nDB_PASS=secret_{random.randint(100, 999)}\\nDEBUG=True\\n"


def generate_content(project, ext):
    if ext == ".py":
        return textwrap.dedent(f"""\
        # {project} logic module
        import numpy as np
        import math
        
        class {project.replace('_', ' ').title().replace(' ', '')}Processor_{random.randint(10,99)}:
            def __init__(self):
                self.threshold = {random.random()}
                
            def optimize(self, input_tensor):
                # Apply normalization
                return input_tensor / np.linalg.norm(input_tensor)
        """)
    if ext == ".ipynb":
        return generate_ipynb(project)
    if ext == ".gitignore":
        return generate_gitignore()
    if ext == ".env":
        return generate_env()
    if ext == ".md":
        return f"# {project} Logs\n\n- Updated hyperparameter tuning script.\n- Loss decreased by {random.randint(1,10)}%\n"
    if ext == ".txt":
        return f"[{datetime.datetime.now()}] WARN: Data distribution shifted in batch {random.randint(1,100)}.\n"
    return "# blank\n"

def random_commit_msg(project, ext):
    verbs = ["implement", "fix issue with", "refactor", "optimize", "add logs to", "test", "update config for"]
    return f"{random.choice(COMMIT_TYPES)}({project}): {random.choice(verbs)} {ext} module structure ({random.randint(1000, 9999)})"

def git(cmd, cwd, env=None):
    return subprocess.run(["git"] + cmd, cwd=cwd, check=True, env=env)

def main():
    repo = REPO_PATH
    os.chdir(repo)
    
    # Initialize projects with realistic files
    for proj in PROJECTS:
        proj_dir = repo / proj
        proj_dir.mkdir(parents=True, exist_ok=True)
        
        # Base files that suit an ML repo
        if not (proj_dir / ".gitignore").exists():
            (proj_dir / ".gitignore").write_text(generate_gitignore())
            
        if not (proj_dir / ".env.example").exists():
            (proj_dir / ".env.example").write_text(generate_env())
            
        if not (proj_dir / "README.md").exists():
            (proj_dir / "README.md").write_text(f"# {proj}\\nAutomated ML Pipeline setup.")
            
        if not (proj_dir / "experiments.ipynb").exists():
            (proj_dir / "experiments.ipynb").write_text(generate_ipynb(proj))

    git(["add", "."], cwd=repo)
    try:
        git(["commit", "-m", "chore: initialize new ML projects with standard python environments"], cwd=repo)
    except subprocess.CalledProcessError:
        pass

    print(f"Generating realistic ML commit history for 2024 and 2025...")

    # Ensure details are correct
    git(["config", "user.name", "Anikate001"], cwd=repo)
    git(["config", "user.email", "anikatesharma923@gmail.com"], cwd=repo)

    total_commits = 0
    days_total = (END_DATE - START_DATE).days

    for day_offset in range(days_total + 1):
        # We start from Jan 1 2024 and go up to Dec 31 2025
        current_date = START_DATE + datetime.timedelta(days=day_offset)
        
        if random.random() > ACTIVE_RATIO:
            continue # Gap day (30% of the time)
            
        commits_today = random.randint(*COMMITS_PER_DAY)
        
        for _ in range(commits_today):
            project = random.choice(PROJECTS)
            # More heavily weighted towards Python and Notebooks
            ext = random.choice([".py", ".py", ".py", ".ipynb", ".ipynb", ".md", ".txt"])
            
            file_id = random.randint(1, 15)
            if ext == ".ipynb":
                filename = repo / project / f"experiment_{file_id}{ext}"
            else:
                filename = repo / project / f"script_{file_id}{ext}"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(generate_content(project, ext))
                
            git(["add", str(filename)], cwd=repo)
            
            msg = random_commit_msg(project, ext)
            commit_date = current_date + datetime.timedelta(
                hours=random.randint(9, 23),
                minutes=random.randint(0, 59),
                seconds=random.randint(0, 59)
            )
            
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = commit_date.isoformat()
            env["GIT_COMMITTER_DATE"] = commit_date.isoformat()
            
            try:
                git(["commit", "-m", msg, "--date", commit_date.isoformat()], cwd=repo, env=env)
                total_commits += 1
            except subprocess.CalledProcessError:
                pass


    print(f"Generated {total_commits} commits.")
    print("Pushing to GitHub...")
    subprocess.run(["git", "push", "origin", BRANCH], cwd=repo, check=True)
    print("Push successful for 2024 and 2025! Check your GitHub activity graph.")

if __name__ == "__main__":
    main()
