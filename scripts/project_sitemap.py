#!/usr/bin/env python3
"""產 sitemap-projects.xml：把同網域各專案站的公開頁告訴搜尋引擎。
做法：從下面名單的首頁出發，順著站內 <a href> 往下走，只收 200、沒標 noindex、canonical 指向自己的頁。
只收「首頁連得到」的頁，沒對外連結的頁不會被列出來。已有自己 sitemap.xml 的站寫在 robots.txt，不重複收。
用法：python3 scripts/project_sitemap.py（約一分鐘內）"""
import concurrent.futures as cf, html, os, re, sys, urllib.parse as up, urllib.request as ur
BASE = "https://yazelin.github.io/"
SITES = """octaink-site rarein yori-growth-log mori-field-notes mycelium larch-box-cat larch-chayu larch-xu-canon larch-xu-fortune
larch-buchan-canon larch-zhenji-canon larch-demilitarized-zone-canon larch-taoyuan-canon larch-eleven-minutes larch-ember larch-sunset
larch-start-line larch-handoff larch-mimic-reborn mori-desktop mori-canvas mori-ear mori-meeting-recorder k-rider wish-pool workshop
web-effects-collector marketing-toolbox marketing-page-checker link-kit lucky-wheel share-preview taiwanize bye-bg cutout-lab AgentPulse
ai-reference-gallery-zh-tw personal-brand-site-starter div-smash battlefield-editor cad-agent""".split()
LIMIT = 400  # 單站上限，防止有參數的頁無限展開
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sitemap-projects.xml")

def get(url):
    try:
        with ur.urlopen(ur.Request(url, headers={"User-Agent": "project-sitemap"}), timeout=15) as r:
            if "html" not in r.headers.get("content-type", ""): return url, None
            return r.geturl(), r.read(2_000_000).decode("utf8", "ignore")
    except Exception:
        return url, None

def clean(u):
    u = up.urldefrag(u)[0].split("?")[0]
    return u[:-10] if u.endswith("/index.html") else u

def crawl(site):
    root = BASE + site + "/"
    seen, todo, found = {root}, [root], []
    while todo and len(seen) <= LIMIT:
        with cf.ThreadPoolExecutor(8) as ex: pages = list(ex.map(get, todo))
        nxt = []
        for asked, (final, h) in zip(todo, pages):
            if h is None or not final.startswith(root): continue
            head = h[:h.lower().find("</head>")]
            if re.search(r'<meta[^>]+name=["\']robots["\'][^>]*noindex', head, re.I) or re.search(r'http-equiv=["\']refresh', head, re.I): continue
            c = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', head)
            if not c or clean(up.urljoin(asked, html.unescape(c.group(1)))) == asked: found.append(asked)
            body = re.sub(r"<script\b.*?</script>", "", h, flags=re.S)
            for x in re.findall(r'<a\b[^>]*?\bhref=["\']([^"\'#]+)', body):
                u = clean(up.urljoin(final, html.unescape(x).strip()))
                if u.startswith(root) and u not in seen and re.search(r"(/|\.html?)$", u): seen.add(u); nxt.append(u)
        todo = nxt
    return site, sorted(found)

def main():
    with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(crawl, SITES))
    for s, f in res: print(f"{len(f):4} {s}" + ("  ← 首頁抓不到，檢查名單" if not f else ""))
    urls = [u for _, f in res for u in f]
    if sum(1 for _, f in res if not f) > 5: sys.exit("太多站抓不到，可能是網路問題，不覆蓋舊檔")
    x = "".join(f"  <url><loc>{html.escape(up.quote(u, safe=':/%'))}</loc></url>\n" for u in urls)
    open(OUT, "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + x + "</urlset>\n")
    print(len(urls), "頁")

if __name__ == "__main__": main()
