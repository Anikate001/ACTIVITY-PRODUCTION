# github_activity_bot_full.py
import os
import random
import subprocess
import datetime
import textwrap
from pathlib import Path
from github import Github, Auth

# ----------------- CONFIG (edit only if you want to tweak) -----------------
GITHUB_USERNAME = "Anikate001"
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
if not GITHUB_TOKEN:
    raise ValueError("Set the GITHUB_TOKEN environment variable before running the script.")

AUTHOR_NAME = "Anikate001"
AUTHOR_EMAIL = "anikatesharma923@gmail.com"

LOCAL_BASE_PATH = Path("C:/Users/HP/github-projects")   # where all repos will be stored
BRANCH = "main"
ACTIVE_DAY_RATIO = 0.7           # 70% days active
COMMITS_PER_DAY_RANGE = (1, 20)  # min and max commits per active day

# Start date (approx last year July 1). Script computes days_back automatically.
START_DATE = datetime.date(2024, 7, 1)
END_DATE = datetime.date.today()
DAYS_BACK = (END_DATE - START_DATE).days

# Repo list: your provided names + additional ML-related repos to total 20
REPO_NAMES = [
    "dynamic-programming",
    "ml-model-zoo",
    "deep-learn-lab",
    "vision-craft",
    "feature-engineer-pro",
    "model-tuner-kit",
    "autoML-playground",
    "mlops-starter-pack",
    "data-pipeline-factory",
    "neural-net-experiments",
    "time-series-wizard",
    # 9 more ML-related repos I add
    "feature-store-kit",
    "model-registry-hub",
    "training-orchestrator",
    "explainability-suite",
    "augmentation-lab",
    "deployment-blueprints",
    "data-versioning-tool",
    "embedding-repository",
    "meta-learning-hub"
]

# Safety quick-test flags (change for full run)
TEST_MODE = False   # set True for a quick test run (small days, few commits), set False for full year
TEST_DAYS = 7      # number of days back for quick test
# ---------------------------------------------------------------------------

# File layout & templates (per repo we will create meaningful files)
FILE_TYPES = {
    ".py": ["src/"],
    ".ipynb": ["notebooks/"],
    ".js": ["src/", "web/"],
    ".css": ["web/"],
    ".html": ["web/"],
    ".md": ["docs/"],
    ".sql": ["database/"],
    ".json": ["config/"],
    ".yml": ["config/"],
    ".txt": ["logs/"]
}

# commit message seeds per repo theme (keeps messages relevant)
REPO_THEMES = {
    "dynamic": ["feat: add DP solution", "fix: improve DP memory", "docs: DP explanation"],
    "ml": ["feat: add training loop", "fix: training bug", "docs: model README"],
    "deep": ["feat: add autoencoder", "fix: backward pass bug", "docs: experiment notes"],
    "vision": ["feat: add augmentation", "fix: preproc bug", "docs: vision pipeline"],
    "feature": ["feat: add feature extractor", "fix: NaN handling", "docs: features guide"],
    "tuner": ["feat: add tuner", "fix: scheduler", "docs: tuning notes"],
    "automl": ["feat: pipeline", "fix: validation", "docs: AutoML guide"],
    "mlops": ["feat: deploy script", "fix: infra script", "docs: MLOps README"],
    "data": ["feat: ETL script", "fix: SQL", "docs: pipeline doc"],
    "neural": ["feat: experiment logging", "fix: initialization", "docs: experiments"],
    "time": ["feat: forecasting model", "fix: resample bug", "docs: TS pipeline"],
    "default": ["feat: update code", "fix: minor bug", "docs: update README"]
}

# ---------------- utility functions ----------------
def safe_choice_theme(repo_name):
    name = repo_name.lower()
    for k in REPO_THEMES:
        if k in name:
            return REPO_THEMES[k]
    return REPO_THEMES["default"]

def git(cmd, cwd, env=None, check=True):
    return subprocess.run(["git"] + cmd, cwd=str(cwd), env=env, check=check)

def write_file(path: Path, content: str, mode="w"):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

# ---------------- content generators ----------------
def generate_readme(repo_name):
    descr = {
        "dynamic-programming": "A curated collection of classical and optimized dynamic programming algorithms with complexity notes and examples.",
    }
    desc = descr.get(repo_name, f"{repo_name}: example machine learning project with code, docs and examples.")
    return f"# {repo_name}\n\n{desc}\n\n## Contents\n- src/: code\n- docs/: documentation\n- web/: small demo\n\n"

def generate_py_ml(repo_name):
    # A genuine small PyTorch training skeleton
    return textwrap.dedent(f"""\
    # {repo_name} - training skeleton
    import torch
    import torch.nn as nn
    import torch.optim as optim
    from torch.utils.data import DataLoader, TensorDataset

    class SimpleModel(nn.Module):
        def __init__(self, in_dim=10, out_dim=1):
            super().__init__()
            self.net = nn.Sequential(
                nn.Linear(in_dim, 64),
                nn.ReLU(),
                nn.Linear(64, out_dim)
            )

        def forward(self, x):
            return self.net(x)

    def train_epoch(model, data_loader, criterion, optimizer, device='cpu'):
        model.train()
        total_loss = 0.0
        for xb, yb in data_loader:
            xb, yb = xb.to(device), yb.to(device)
            pred = model(xb)
            loss = criterion(pred, yb)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        return total_loss / len(data_loader)

    def make_dummy_loader(n=100):
        X = torch.randn(n, 10)
        y = torch.randn(n, 1)
        return DataLoader(TensorDataset(X, y), batch_size=16)

    def main():
        model = SimpleModel()
        loader = make_dummy_loader()
        criterion = nn.MSELoss()
        optimizer = optim.Adam(model.parameters(), lr=1e-3)
        for epoch in range(3):
            loss = train_epoch(model, loader, criterion, optimizer)
            print(f"epoch {{epoch}} loss={{loss}}")

    if __name__ == "__main__":
        main()
    """)

def generate_py_dp(repo_name):
    return textwrap.dedent(f"""\
    # {repo_name} - sample DP implementations
    def knapsack(values, weights, W):
        n = len(values)
        dp = [[0]*(W+1) for _ in range(n+1)]
        for i in range(1, n+1):
            for w in range(1, W+1):
                if weights[i-1] <= w:
                    dp[i][w] = max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1])
                else:
                    dp[i][w] = dp[i-1][w]
        return dp[n][W]

    def fib(n):
        if n<2: return n
        dp=[0]*(n+1)
        dp[0], dp[1] = 0,1
        for i in range(2,n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]
    """)

def generate_js_demo(repo_name):
    return f"// JS demo for {repo_name}\nfunction show(){ console.log('Demo for {repo_name}'); }\n"

def generate_html_demo(repo_name):
    return f"<!doctype html><html><head><meta charset='utf-8'><title>{repo_name}</title></head><body><h1>{repo_name}</h1><p>Demo page</p></body></html>"

def generate_css(repo_name):
    return "body{font-family: Arial, sans-serif;}\n"

def generate_sql(repo_name):
    return f"-- Example table for {repo_name}\nCREATE TABLE records_{random.randint(1,999)} (id INT PRIMARY KEY, value TEXT);\n"

def generate_config_json(repo_name):
    return f'{{"project": "{repo_name}", "version": "0.1"}}\n'

def generate_notebook_stub(repo_name):
    # very small notebook json skeleton (keeps file small)
    nb = {
      "cells": [
        {"cell_type": "markdown", "metadata": {}, "source": [f"# Notebook for {repo_name}\\n"]},
        {"cell_type": "code", "metadata": {}, "source": ["print('Hello')"], "outputs": [], "execution_count": None}
      ],
      "metadata": {},
      "nbformat": 4,
      "nbformat_minor": 5
    }
    import json
    return json.dumps(nb, indent=2)

# map extension -> generator
GENERATOR_MAP = {
    ".md": lambda repo: generate_readme(repo),
    ".py": lambda repo: generate_py_ml(repo) if ("ml" in repo or "deep" in repo or "model" in repo or "neural" in repo) else (generate_py_dp(repo) if "dynamic" in repo else "# util\n"),
    ".ipynb": lambda repo: generate_notebook_stub(repo),
    ".js": lambda repo: generate_js_demo(repo),
    ".html": lambda repo: generate_html_demo(repo),
    ".css": lambda repo: generate_css(repo),
    ".sql": lambda repo: generate_sql(repo),
    ".json": lambda repo: generate_config_json(repo),
    ".yml": lambda repo: f"{repo}_setting: true\n",
    ".txt": lambda repo: f"Log for {repo} @ {datetime.datetime.now().isoformat()}\n"
}

# ---------------- core logic ----------------
def create_or_skip_repo(gh, name):
    try:
        user = gh.get_user()
        # try to get repo; if exists, skip creation
        try:
            repo = user.get_repo(name)
            print(f"[INFO] Repo {name} already exists on GitHub.")
            return repo
        except:
            pass
        # create
        repo = user.create_repo(name=name, private=True, auto_init=True)
        print(f"[CREATED] Repo: {name}")
        return repo
    except Exception as e:
        print(f"[WARN] Could not create repo {name}: {e}")
        return None

def populate_repo(local_repo: Path, repo_name: str, days_back: int, active_ratio: float, commits_range: tuple):
    """
    Create files, make commits backdated for days_back days.
    """
    # ensure a git repo exists locally; if not, initialize and set remote
    if not (local_repo / ".git").exists():
        # initialize empty repo and set remote
        git(["init"], cwd=local_repo)
        remote_url = f"https://{GITHUB_USERNAME}:{GITHUB_TOKEN}@github.com/{GITHUB_USERNAME}/{repo_name}.git"
        # set branch
        git(["checkout", "-b", BRANCH], cwd=local_repo)
        git(["remote", "add", "origin", remote_url], cwd=local_repo)

    # set local git identity so commits match your account
    git(["config", "user.name", AUTHOR_NAME], cwd=local_repo)
    git(["config", "user.email", AUTHOR_EMAIL], cwd=local_repo)

    total_commits = 0
    for day_offset in range(days_back, 0, -1):
        date = datetime.datetime.now() - datetime.timedelta(days=day_offset)
        if random.random() > active_ratio:
            continue  # gap day

        commits_today = random.randint(*commits_range)
        for _ in range(commits_today):
            # pick an extension and folder
            ext = random.choice(list(FILE_TYPES.keys()))
            folder = random.choice(FILE_TYPES[ext])
            folder_path = local_repo / folder
            folder_path.mkdir(parents=True, exist_ok=True)

            # choose a filename strategy: sometimes edit existing, sometimes new
            existing = list(folder_path.glob(f"*{ext}"))
            if existing and random.random() < 0.25:
                filename = random.choice(existing)
                mode = "a"
            else:
                filename = folder_path / f"{repo_name.replace('/', '-')}_{random.randint(1,999)}{ext}"
                mode = "w"

            content_generator = GENERATOR_MAP.get(ext, lambda r: f"Generated content for {r}\n")
            content = content_generator(repo_name)

            # when appending, sometimes append small useful code/comments
            if mode == "a":
                with open(filename, "a", encoding="utf-8") as f:
                    f.write("\n# auto-update\n")
                    f.write(content[: min(len(content), 400)])
            else:
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(content)

            # stage & commit with backdated timestamp
            git(["add", str(filename)], cwd=local_repo)

            commit_time = date + datetime.timedelta(
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59),
                seconds=random.randint(0, 59)
            )
            iso = commit_time.isoformat()
            env = os.environ.copy()
            env["GIT_AUTHOR_NAME"] = AUTHOR_NAME
            env["GIT_AUTHOR_EMAIL"] = AUTHOR_EMAIL
            env["GIT_COMMITTER_NAME"] = AUTHOR_NAME
            env["GIT_COMMITTER_EMAIL"] = AUTHOR_EMAIL
            env["GIT_AUTHOR_DATE"] = iso
            env["GIT_COMMITTER_DATE"] = iso

            msg_choices = safe_choice_theme(repo_name)
            msg = random.choice(msg_choices)
            subprocess.run(["git", "commit", "-m", msg, "--date", iso], cwd=str(local_repo), env=env, check=True)
            total_commits += 1

    # push changes (force to avoid remote conflicts)
    try:
        git(["push", "origin", BRANCH, "--force"], cwd=local_repo)
        print(f"[PUSHED] {repo_name} -> origin/{BRANCH} (commits: {total_commits})")
    except Exception as e:
        print(f"[WARN] Push failed for {repo_name}: {e}")

# ---------------- main entry ----------------
def main():
    # compute days_back
    days_back = TEST_DAYS if TEST_MODE else DAYS_BACK
    print(f"Running in {'TEST' if TEST_MODE else 'FULL'} mode. Days back: {days_back}")

    gh = Github(auth=Auth.Token(GITHUB_TOKEN))

    LOCAL_BASE_PATH.mkdir(parents=True, exist_ok=True)

    for repo_name in REPO_NAMES:
        print(f"\n==== Processing repo: {repo_name} ====")
        # attempt to create repo (if token allows), otherwise continue
        repo = create_or_skip_repo(gh, repo_name)

        local_repo = LOCAL_BASE_PATH / repo_name
        # create dir if not present
        local_repo.mkdir(parents=True, exist_ok=True)

        # if remote not set, try to set remote using HTTPS embed token
        if not (local_repo / ".git").exists():
            # We'll initialize inside populate_repo
            pass
        else:
            print(f"[INFO] Local repo folder exists for {repo_name} (contains .git: {(local_repo/'.git').exists()})")

        # pre-generate key project files for authenticity
        # README
        write_file(local_repo / "README.md", generate_readme(repo_name))
        # requirements
        write_file(local_repo / "requirements.txt", "torch\nnumpy\nscikit-learn\n")
        # simple web demo
        write_file(local_repo / "web" / "index.html", generate_html_demo(repo_name))
        write_file(local_repo / "web" / "style.css", generate_css(repo_name))
        write_file(local_repo / "web" / "app.js", generate_js_demo(repo_name))
        # sample code files
        py_content = GENERATOR_MAP[".py"](repo_name)
        write_file(local_repo / "src" / "main.py", py_content)
        write_file(local_repo / "docs" / "USAGE.md", f"# Usage for {repo_name}\n\nRun src/main.py\n")
        write_file(local_repo / "config" / "config.json", generate_config_json(repo_name))
        write_file(local_repo / "database" / "schema.sql", generate_sql(repo_name))

        # now populate with backdated commits and push
        populate_repo(local_repo, repo_name, days_back, ACTIVE_DAY_RATIO, COMMITS_PER_DAY_RANGE)

    print("\nAll done. If TEST_MODE=True you can now set TEST_MODE=False and re-run for full year.")

if __name__ == "__main__":
    main()
