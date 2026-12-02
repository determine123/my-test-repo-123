import os
import subprocess
import sys

print("Script started...")

# 1. Get token automatically
try:
    token = subprocess.check_output(['gh', 'auth', 'token'], text=True).strip()
    os.environ['GITHUB_TOKEN'] = token
    print("Token acquired successfully.")
except Exception as e:
    print("Failed to get token. Make sure 'gh auth login' is done.")
    sys.exit(1)

# 2. Set repository details
REPO_NAME = "my-sync-repo"
USERNAME = "determine123"
print("Target repo: https://github.com/" + USERNAME + "/" + REPO_NAME)

# 3. Create a dummy file so git has something to commit
with open("hello.txt", "w", encoding="utf-8") as f:
    f.write("Hello GitHub from Python Script!\n")

# 4. Run Git commands
commands = [
    "git init",
    "git add .",
    'git commit -m "Auto sync from script"',
    "git branch -M main",
    "git remote add origin https://github.com/" + USERNAME + "/" + REPO_NAME + ".git",
    "gh repo create " + REPO_NAME + " --public --source=. --remote=origin --push"
]

for cmd in commands:
    print("\n> Running: " + cmd)
    result = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    if result.returncode != 0:
        print("Warning/Error: " + (result.stderr.strip() or result.stdout.strip()))
    else:
        print("Success")

print("\nDone! Check your GitHub.")