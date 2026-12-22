import json, urllib.request, pathlib, html, sys
INVITE = "vBQgUJkvyB"
DOMAIN = "error.coritan.gg"
UA = {"User-Agent": "Mozilla/5.0 (invite-page-updater)"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return r.read()

try:
    j = json.loads(get(f"https://discord.com/api/v10/invites/{INVITE}?with_counts=true"))
    g = j["guild"]
    name, online, members = g["name"], j["approximate_presence_count"], j["approximate_member_count"]
    if g.get("icon"):
        base = f"https://cdn.discordapp.com/icons/{g['id']}/{g['icon']}.png"
        pathlib.Path("icon.png").write_bytes(get(base + "?size=512"))
        pathlib.Path("favicon.png").write_bytes(get(base + "?size=128"))
except Exception as e:
    print("Update failed, keeping old page:", e)
    sys.exit(0)

f = lambda n: f"{n:,}"
page = pathlib.Path("index.template.html").read_text(encoding="utf-8")
for k, v in {"NAME": html.escape(name), "ONLINE": f(online), "MEMBERS": f(members),
             "DOMAIN": DOMAIN, "INVITE": INVITE}.items():
    page = page.replace("{{" + k + "}}", v)
pathlib.Path("index.html").write_text(page, encoding="utf-8")
print("Updated:", name, online, members)
