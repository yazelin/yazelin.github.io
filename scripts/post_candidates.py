"""列出「做了、但部落格還沒寫」的題材。

用法:python3 scripts/post_candidates.py [天數,預設 21]
看兩個來源:公開 repo 這段時間的提交(扣掉機器人),和這段時間新上架的 Larch 作品。
_posts/ 裡已經連到該 repo 的公開站或作品頁的就不列。只列題材,不寫文章也不發布。
"""
import datetime, glob, json, os, re, sys, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 21
SINCE = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
# 每天自動提交、本來就不是單篇題材的 repo
# model-gateway:亞澤 12-24 決定不寫
SKIP = {"model-gateway", "yazelin.github.io", "yazelin", "catime", "mori-field-notes", "yori-growth-log", "larch-showcase", "ai-font-styles"}
AUTO = re.compile(r"^(chore|ci|docs|test|build|data|now)\b|^Merge ", re.I)


def get(url):
    head = {"User-Agent": "post-candidates"}
    if "api.github.com" in url and os.environ.get("GITHUB_TOKEN"):
        head["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30).read())


posts = "\n".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(ROOT, "_posts", "*.md")))
lines = []

works = get("https://raw.githubusercontent.com/yazelin/larch-showcase/main/data/works.json")["works"]
new = [w for w in works if w.get("visibility") == "public" and w["publishedAt"] > SINCE and w["id"][:8] not in posts]
if new:
    lines.append("## 新上架、還沒寫的 Larch 作品\n")
    lines += [f"- [{w['title']}](https://larch.ink/play/market/{w['id']})（{w['publishedAt'][:10]}）" for w in new]

rows = []
for r in get("https://api.github.com/users/yazelin/repos?sort=pushed&per_page=40"):
    if r["fork"] or r["name"] in SKIP or r["pushed_at"] < SINCE: continue
    if re.search(rf"yazelin(\.github\.io)?/{re.escape(r['name'])}(?![\w-])", posts): continue
    try: cs = get(f"{r['url']}/commits?since={SINCE}&per_page=100")
    except OSError as exc:
        print(f"{r['name']} 讀不到提交，略過：{exc}", file=sys.stderr); continue
    msgs = [c["commit"]["message"].split("\n")[0] for c in cs if "[bot]" not in c["commit"]["author"]["name"]]
    real = [m for m in msgs if not AUTO.match(m)]
    if len(real) >= 3: rows.append((len(real), r, real[:4]))
if rows:
    lines.append("\n## 動得多、還沒寫的 repo\n")
    for n, r, ms in sorted(rows, key=lambda x: -x[0]):
        lines.append(f"- [{r['name']}]({r['html_url']})：{n} 筆提交。{r['description'] or ''}")
        lines += [f"  - {m}" for m in ms]
print("\n".join(lines) or "這段時間沒有漏寫的題材。")
