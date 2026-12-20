"""Daily 'Agent log': summarizes Manohar's recent public GitHub activity with Groq."""
import json, os, re, urllib.request, datetime

TOKEN = os.environ["GITHUB_TOKEN"]
USER = os.environ.get("GH_USER", "Manohar8142")
MODEL = os.environ.get("MODEL", "llama-3.3-70b-versatile")
GROQ = os.environ.get("GROQ_API_KEY", "")

def get(url):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())

events = get(f"https://api.github.com/users/{USER}/events/public?per_page=60")
lines = []
for e in events:
    repo = e["repo"]["name"].split("/")[-1]
    if repo == USER:
        continue
    if e["type"] == "PushEvent":
        for c in e["payload"].get("commits", [])[:5]:
            lines.append(f"{e['created_at'][:10]} {repo}: commit '{c['message'].splitlines()[0][:100]}'")
    elif e["type"] in ("PullRequestEvent", "IssuesEvent", "CreateEvent", "ReleaseEvent", "WatchEvent", "ForkEvent"):
        lines.append(f"{e['created_at'][:10]} {repo}: {e['type']} {e['payload'].get('action','')}")
activity = "\n".join(lines[:40]) or "no public activity this week"

prompt = ("Write Manohar's 'agent log' for his GitHub profile from this public activity. "
          "Exactly 3 markdown bullet lines, each starting with an emoji, under 20 words each, present tense, "
          "concrete (name the repo), no hype, no made-up facts. If activity is thin, say what he's focusing on "
          "(agentic AI, voice agents, agent security) without inventing commits.\n\n" + activity)
try:
    req = urllib.request.Request("https://api.groq.com/openai/v1/chat/completions", method="POST",
        data=json.dumps({"model": MODEL, "temperature": 0.4, "messages": [{"role": "user", "content": prompt}]}).encode(),
        headers={"Authorization": f"Bearer {GROQ}", "Content-Type": "application/json", "User-Agent": "manohar-agent"})
    with urllib.request.urlopen(req, timeout=60) as r:
        log = json.loads(r.read())["choices"][0]["message"]["content"].strip()
except Exception as e:
    print("model error:", e)
    raise SystemExit(0)

stamp = datetime.datetime.utcnow().strftime("%d %b %Y")
block = f"<!--LOG:START-->\n{log}\n\n<sub>✍️ Written by an agent from my public commits · updated {stamp}</sub>\n<!--LOG:END-->"
readme = open("README.md").read()
readme = re.sub(r"<!--LOG:START-->.*?<!--LOG:END-->", block, readme, flags=re.S)
open("README.md", "w").write(readme)
