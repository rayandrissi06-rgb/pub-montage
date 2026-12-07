"""Télécharge les vidéos (réels + vidéos des publications) d'un compte Instagram.

Usage : python3 outils/insta_reels.py COOKIES.txt COMPTE [COMPTE ...] [--max N]

- COOKIES.txt : cookies instagram.com exportés au format Netscape (session connectée).
- Range dans insta/<compte>/ : AAAA-MM-JJ_<code>[_n].mp4 + index.json (légende, vues, durée…).
- Reprend sans retélécharger ce qui existe déjà ; pauses entre requêtes pour ménager le compte.
Python standard uniquement (urllib) : passe par l'API web d'Instagram, pas de dépendance.
"""
import http.cookiejar
import json
import os
import random
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36")


class Insta:
    def __init__(self, cookies_path):
        self.jar = http.cookiejar.MozillaCookieJar(cookies_path)
        self.jar.load(ignore_discard=True, ignore_expires=True)
        csrf = next((c.value for c in self.jar if c.name == "csrftoken"), "")
        self.opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(self.jar))
        self.headers = {
            "User-Agent": UA,
            "Accept": "*/*",
            "X-IG-App-ID": "936619743392459",
            "X-ASBD-ID": "129477",
            "X-CSRFToken": csrf,
            "X-Requested-With": "XMLHttpRequest",
            "Origin": "https://www.instagram.com",
        }

    def api(self, path, params=None, data=None, referer="https://www.instagram.com/"):
        url = "https://www.instagram.com/api/v1/" + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        body = urllib.parse.urlencode(data).encode() if data is not None else None
        req = urllib.request.Request(url, data=body, headers=dict(self.headers, Referer=referer))
        if body is not None:
            req.add_header("Content-Type", "application/x-www-form-urlencoded")
        time.sleep(random.uniform(2.5, 5.0))
        with self.opener.open(req, timeout=40) as r:
            return json.loads(r.read().decode())

    def download(self, url, dest):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.instagram.com/"})
        tmp = dest + ".part"
        with self.opener.open(req, timeout=120) as r, open(tmp, "wb") as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                f.write(chunk)
        os.replace(tmp, dest)
        time.sleep(random.uniform(1.0, 2.5))


def best_video(media):
    vv = media.get("video_versions") or []
    return max(vv, key=lambda v: v.get("width", 0) * v.get("height", 0)) if vv else None


def videos_of(media):
    """[(n, media)] des vidéos d'une publication (carrousel compris)."""
    if media.get("media_type") == 8:
        return [(i + 1, m) for i, m in enumerate(media.get("carousel_media") or [])
                if m.get("media_type") == 2]
    return [(0, media)] if media.get("media_type") == 2 else []


def fetch_account(ig, user, limit):
    out_dir = os.path.join(ROOT, "insta", user)
    os.makedirs(out_dir, exist_ok=True)
    index_path = os.path.join(out_dir, "index.json")
    index = json.load(open(index_path)) if os.path.exists(index_path) else {}

    ref = "https://www.instagram.com/%s/" % user
    prof = ig.api("users/web_profile_info/", {"username": user}, referer=ref)["data"]["user"]
    uid = prof["id"]
    print("%s : id %s, %s publications" % (user, uid, prof["edge_owner_to_timeline_media"]["count"]), flush=True)

    medias, seen = [], set()

    def add(m):
        if m and m.get("pk") not in seen:
            seen.add(m.get("pk"))
            medias.append(m)

    # 1) onglet Réels
    max_id = ""
    while len(medias) < limit:
        r = ig.api("clips/user/", data={"target_user_id": uid, "page_size": 12,
                                       "include_feed_video": "true", "max_id": max_id}, referer=ref + "reels/")
        for it in r.get("items", []):
            add(it.get("media"))
        pi = r.get("paging_info") or {}
        if not pi.get("more_available") or not pi.get("max_id"):
            break
        max_id = pi["max_id"]
    print("  réels listés : %d" % len(medias), flush=True)

    # 2) publications (vidéos et carrousels avec vidéo)
    max_id = None
    while len(medias) < limit * 2:
        params = {"count": 12}
        if max_id:
            params["max_id"] = max_id
        r = ig.api("feed/user/%s/" % uid, params, referer=ref)
        for it in r.get("items", []):
            if videos_of(it):
                add(it)
        if not r.get("more_available") or not r.get("next_max_id"):
            break
        max_id = r["next_max_id"]
    print("  avec les publications : %d" % len(medias), flush=True)

    n_new = 0
    for m in medias:
        code = m.get("code")
        date = datetime.fromtimestamp(m.get("taken_at", 0), timezone.utc).strftime("%Y-%m-%d")
        cap = ((m.get("caption") or {}).get("text") or "").strip()
        for n, vm in videos_of(m):
            v = best_video(vm)
            if not v:
                continue
            name = "%s_%s%s.mp4" % (date, code, "_%d" % n if n else "")
            dest = os.path.join(out_dir, name)
            index[name] = {
                "url": "https://www.instagram.com/p/%s/" % code,
                "date": date, "caption": cap,
                "views": m.get("play_count") or m.get("view_count"),
                "likes": m.get("like_count"),
                "duration": vm.get("video_duration"),
                "size": "%sx%s" % (v.get("width"), v.get("height")),
            }
            if os.path.exists(dest):
                continue
            try:
                ig.download(v["url"], dest)
                n_new += 1
                print("  ↓ %s (%s, %.0fs)" % (name, index[name]["size"], vm.get("video_duration") or 0), flush=True)
            except Exception as e:
                print("  ✗ %s : %s" % (name, e), flush=True)
            json.dump(index, open(index_path, "w"), ensure_ascii=False, indent=1)
    json.dump(index, open(index_path, "w"), ensure_ascii=False, indent=1)
    print("%s : %d nouvelles vidéos, %d au total" % (user, n_new, len(index)), flush=True)


def main():
    args = sys.argv[1:]
    limit = 200
    if "--max" in args:
        i = args.index("--max")
        limit = int(args[i + 1])
        del args[i:i + 2]
    cookies, users = args[0], args[1:]
    ig = Insta(cookies)
    for u in users:
        fetch_account(ig, u, limit)


if __name__ == "__main__":
    main()
