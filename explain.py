import json, os, pathlib, urllib.error, urllib.request

log = ""
for name in ["log.txt", "trivy.txt"]:
    path = pathlib.Path(name)
    if path.exists():
        log += path.read_text(errors="replace")[-4000:]

prompt = "A CI pipeline failed. Explain the likely cause and fix in simple words:\n" + log
request = urllib.request.Request(
    "https://api.groq.com/openai/v1/chat/completions",
    data=json.dumps({"model": "openai/gpt-oss-20b", "messages": [{"role": "user", "content": prompt}]}).encode(),
    headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + os.environ["GROQ_API_KEY"].strip(),
        "User-Agent": "ci-explainer",
    },
)
try:
    response = urllib.request.urlopen(request, timeout=60)
except urllib.error.HTTPError as error:
    raise SystemExit(error.read().decode())
with response:
    result = json.load(response)

print(result["choices"][0]["message"]["content"])
