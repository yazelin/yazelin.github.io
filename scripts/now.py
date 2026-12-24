"""更新首頁「現在」區塊的資料:_data/now.json

用法:python3 scripts/now.py          抓一次,有變才寫檔
每一格各自抓,抓不到就保留上次的內容,不會把整份弄空。
來源都是公開的:格莉奇的 YouTube 頻道、優理日記、Mori 筆記、larch-showcase、catime。
活動場次不在這裡:首頁直接讀 events/ 的頁面。
"""
import datetime, json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_data", "now.json")
CHANNEL = "UCOHVli1DTLBMG5caiSSEyPQ"          # @glitch-4kb
RAW = "https://raw.githubusercontent.com/yazelin/"
SITE = "https://yazelin.github.io/"
TPE = datetime.timezone(datetime.timedelta(hours=8))


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "zh-TW"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")


def video(vid, title, kind, date=""):
    title = re.sub(r"\s*#\S+", "", title).strip()
    return {"title": title, "url": f"https://www.youtube.com/{'shorts/' if kind == 'short' else 'watch?v='}{vid}",
            "img": f"https://i.ytimg.com/vi/{vid}/{'oardefault' if kind == 'short' else 'hqdefault'}.jpg", "date": date}


def glitch():
    """先讀官方 RSS(有日期);RSS 偶爾回 5xx,改讀頻道的 Shorts 頁(沒有日期)。"""
    try:
        ns = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015"}
        for e in ET.fromstring(get(f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}")).findall("a:entry", ns):
            href = e.find("a:link", ns).get("href")
            if "/shorts/" in href:
                return video(e.find("y:videoId", ns).text, e.find("a:title", ns).text, "short", e.find("a:published", ns).text[:10])
    except Exception as exc:  # noqa: BLE001 換下一個來源
        print("RSS 失敗,改讀頻道頁:", exc, file=sys.stderr)
    html = get("https://www.youtube.com/@glitch-4kb/shorts")
    data = json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>", html).group(1))
    found = []

    def walk(o):
        if isinstance(o, dict):
            if "shortsLockupViewModel" in o:
                m = o["shortsLockupViewModel"]
                found.append((m["onTap"]["innertubeCommand"]["reelWatchEndpoint"]["videoId"], m["overlayMetadata"]["primaryText"]["content"]))
                return
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(data)
    return video(found[0][0], found[0][1], "short")


def yori():
    d = json.loads(get(RAW + "yori-growth-log/main/docs/entries.json"))
    e = max(d if isinstance(d, list) else d["entries"], key=lambda x: x["day"])
    base = SITE + "yori-growth-log/"
    return {"title": e["short_title"], "text": e["summary"], "day": e["day"], "date": e["date"],
            "url": base + e["entry"].replace("docs/", "", 1),
            "img": base + e["image"].replace("docs/assets/", "assets/thumbs/", 1)}


def mori():
    n = max(json.loads(get(RAW + "mori-field-notes/main/docs/notes.json")), key=lambda x: x["date"])
    text = re.sub(r"<[^>]+>", " ", n["content"]).split("\n")[0].strip()
    return {"title": n["title"], "text": text if len(text) <= 90 else text[:88].rstrip("，、 ") + "…", "date": n["date"], "url": SITE + "mori-field-notes/"}


def larch():
    d = json.loads(get(RAW + "larch-showcase/main/data/works.json"))
    w = max((x for x in d["works"] if x.get("visibility") == "public"), key=lambda x: x["publishedAt"])
    text = re.split(r"\n|(?<=。)", w["description"].strip())[0]
    return {"count": d["summary"]["total_works"], "plays": d["summary"]["total_plays"], "title": w["title"], "text": text,
            "date": w["publishedAt"][:10], "url": "https://larch.ink/play/market/" + w["id"], "img": w["coverUrl"]}


def catime():
    ok = [c for c in json.loads(get(RAW + "catime/main/catlist.json")) if c.get("status") == "success"]
    c = ok[-1]
    return {"count": len(ok), "title": c["title"], "date": c["timestamp"][:10], "url": SITE + "catime/", "img": c["url"]}


def main():
    try: old = json.load(open(OUT, encoding="utf-8"))
    except (OSError, ValueError): old = {}
    new = {k: v for k, v in old.items() if k != "updated"}
    for name, fn in (("glitch", glitch), ("yori", yori), ("mori", mori), ("larch", larch), ("catime", catime)):
        try:
            got = fn()
            # 同一支影片換了來源沒有日期時,留住原本的日期
            if not got.get("date") and new.get(name, {}).get("url") == got.get("url"): got["date"] = new[name].get("date", "")
            new[name] = got
        except Exception as exc:  # noqa: BLE001 單格失敗不影響其他格
            print(f"{name} 抓不到,保留上次的:{exc}", file=sys.stderr)
    if new == {k: v for k, v in old.items() if k != "updated"}:
        print("沒有變化"); return
    new["updated"] = datetime.datetime.now(TPE).strftime("%Y-%m-%d %H:%M")
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(new, f, ensure_ascii=False, indent=1); f.write("\n")
    print("已更新", new["updated"])


if __name__ == "__main__":
    main()
