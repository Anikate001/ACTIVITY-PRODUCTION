import os
import random
import subprocess
import datetime
from pathlib import Path
import textwrap

# ================= CONFIG ================= #
REPO_PATH = Path(__file__).resolve().parent
DAYS_BACK = 365
ACTIVE_RATIO = 0.90 # ~90% coverage to ensure white and green tiles naturally
COMMITS_PER_DAY = (1, 15)
BRANCH = "main"

PROJECTS = [
    "deep_learning_engine",
    "nlp_transformer_models",
    "computer_vision_lab",
    "mlops_pipeline_toolkit",
    "reinforcement_learning_agent",
    "predictive_analytics_api"
]

COMMIT_TYPES = ["feat", "fix", "docs", "style", "refactor", "chore", "perf", "test"]

def generate_ml_content(project, ext):
    if ext == ".py":
        return textwrap.dedent(f"""\
        # {project} module
        import random
        
        def process_data_{random.randint(100,999)}(input_data):
            # Model inference placeholder
            return [x * {random.random()} for x in input_data]
            
        class ModelManager_{random.randint(10,99)}:
            def __init__(self):
                self.version = "1.{random.randint(0,9)}.{random.randint(0,9)}"
                
            def train(self):
                print("Training initiated...")
                return True
        """)
    if ext == ".json":
        return f'{{\n  "project": "{project}",\n  "version": "1.0.{random.randint(0,100)}",\n  "active": true\n}}\n'
    if ext == ".md":
        return f"# {project} Update\n\n- Improved accuracy by {random.randint(1,5)}%\n- Fixed data pipeline bottleneck\n"
    if ext == ".txt":
        return f"[{datetime.datetime.now()}] INFO: Training epoch {random.randint(1,100)} completed.\n"
    return "# generic content\n"

def random_commit_msg(project, ext):
    verbs = ["update", "refactor", "improve", "fix", "add feature to", "clean up", "optimize"]
    return f"{random.choice(COMMIT_TYPES)}({project}): {random.choice(verbs)} module component ({random.randint(100,999)})"

def git(cmd, cwd, env=None):
    return subprocess.run(["git"] + cmd, cwd=cwd, check=True, env=env)

def main():
    repo = REPO_PATH
    os.chdir(repo)
    
    # Initialize projects
    for proj in PROJECTS:
        (repo / proj).mkdir(parents=True, exist_ok=True)
        init_file = repo / proj / f"README.md"
        if not init_file.exists():
            with open(init_file, "w") as f:
                f.write(f"# {proj}\nMachine learning project repository.")

    git(["add", "."], cwd=repo)
    try:
        git(["commit", "-m", "chore: initialize ML projects"], cwd=repo)
    except subprocess.CalledProcessError:
        pass # Nothing to commit

    print(f"Generating realistic ML commit history for {DAYS_BACK} days...")

    # Set up email and name directly via config to be safe
    git(["config", "user.name", "Anikate001"], cwd=repo)
    git(["config", "user.email", "anikatesharma923@gmail.com"], cwd=repo)

    total_commits = 0

    # Go day by day from DAYS_BACK days ago to today
    for day_offset in range(DAYS_BACK, -1, -1):
        if random.random() > ACTIVE_RATIO:
            continue # Gap day for white tile
            
        date = datetime.datetime.now() - datetime.timedelta(days=day_offset)
        commits_today = random.randint(*COMMITS_PER_DAY)
        
        for _ in range(commits_today):
            project = random.choice(PROJECTS)
            ext = random.choice([".py", ".py", ".md", ".json", ".txt"])
            
            # Keep the number of files reasonable per project
            file_id = random.randint(1, 20)
            filename = repo / project / f"module_{file_id}{ext}"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(generate_ml_content(project, ext))
                
            git(["add", str(filename)], cwd=repo)
            
            msg = random_commit_msg(project, ext)
            commit_date = date + datetime.timedelta(
                hours=random.randint(8, 22), # Working hours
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
                pass # Nothing changed in this random iteration

    print(f"Generated {total_commits} commits.")
    print("Pushing to GitHub...")
    
    # Push the changes. Since this is for the activity production, we push to main.
    subprocess.run(["git", "push", "origin", BRANCH], cwd=repo, check=True)
    print("Push successful! Check your GitHub activity graph.")

if __name__ == "__main__":
    main()
