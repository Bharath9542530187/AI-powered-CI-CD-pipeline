import os
import subprocess

files = subprocess.run(
    ["git", "diff", "--name-only", "HEAD~1", "HEAD"],
    capture_output=True, text=True, check=True,
).stdout.split()

points = {
    ".github/": 4,
    "Dockerfile": 3,
    "k8s.yaml": 3,
    "requirements.txt": 2,
    "app.py": 2,
    "test_app.py": 2,
}

score = 0
for file in files:
    for name, value in points.items():
        if file == name or (name.endswith("/") and file.startswith(name)):
            score += value

level = "high" if score >= 4 else "low"
message = f"Risk score: {score} ({level}). Changed files: {', '.join(files)}"

print(message)
with open(os.environ["GITHUB_OUTPUT"], "a") as output:
    output.write(f"level={level}\n")
with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
    summary.write("## Risk score\n\n" + message + "\n")
