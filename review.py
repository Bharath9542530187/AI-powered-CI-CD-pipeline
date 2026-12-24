import json
import os
import subprocess
import urllib.request

diff = subprocess.run(
    ["git", "diff", "HEAD~1", "HEAD"], capture_output=True, text=True, check=True
).stdout[:6000]

prompt = (
    "Review this code change. List bugs and security risks in short, simple points. "
    "If there are none, say so.\n\n" + diff
)

request = urllib.request.Request(
    "https://api.groq.com/openai/v1/chat/completions",
    data=json.dumps(
        {"model": "openai/gpt-oss-20b", "messages": [{"role": "user", "content": prompt}]}
    ).encode(),
    headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + os.environ["GROQ_API_KEY"].strip(),
        "User-Agent": "ci-reviewer",
    },
)

with urllib.request.urlopen(request, timeout=60) as response:
    review = json.load(response)["choices"][0]["message"]["content"]

print(review)
with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
    summary.write("## AI code review\n\n" + review + "\n")
