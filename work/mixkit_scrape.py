import re, sys, json, subprocess, os, html
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
kind = sys.argv[1]   # sfx | music
cats = sys.argv[2:]
cat_db = {}
for c in cats:
    for page in (1, 2):
        url = f"https://mixkit.co/free-{'sound-effects' if kind=='sfx' else 'stock-music'}/{c}/" + (f"?page={page}" if page > 1 else "")
        p = subprocess.run(["curl", "-sL", "--max-time", "40", "-A", UA, url], capture_output=True)
        s = p.stdout.decode("utf-8", "ignore")
        items = s.split('class="item-grid__item"')[1:]
        for it in items:
            m = re.search(r'preview-url-value="([^"]+)"', it); iid = re.search(r'item-id-value="(\d+)"', it)
            t = re.search(r'item-grid-card__title">\s*(.*?)\s*</h2>', it, re.S)
            d = re.search(r'data-test-id="duration">\s*([\d:]+)', it)
            a = re.search(r'music-preview__author">\s*by\s*(.*?)\s*<', it, re.S)
            if not (m and iid and t): continue
            k = iid.group(1)
            e = cat_db.setdefault(k, dict(id=k, title=html.unescape(t.group(1).strip()), dur=d.group(1) if d else "", url=m.group(1), artist=a.group(1).strip() if a else "", cats=[]))
            if c not in e["cats"]: e["cats"].append(c)
        if not items: break
out = f"work/web/mixkit_{kind}.json"
old = json.load(open(out)) if os.path.exists(out) else {}
for k, v in cat_db.items():
    if k in old: old[k]["cats"] = sorted(set(old[k]["cats"]) | set(v["cats"]))
    else: old[k] = v
json.dump(old, open(out, "w"), ensure_ascii=False, indent=0)
print(len(cat_db), "items scraped,", len(old), "total")
