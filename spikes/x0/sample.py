"""X0 signal-density spike: draw a labeled-sample candidate set from Bluesky search.

Throwaway research code (authorized 2026-12-03). Not part of the application.
Writes data ONLY to the output directory given on the command line; never into the repo.

Method (see docs/research/x0-signal-study.md):
- For each arm (query) and each calendar month in the window, read the month's hitsTotal
  (volume estimate, approximate and capped by the search service).
- Allocate the arm's sample across months in proportion to volume.
- Within a month, pick uniformly random 1-hour windows; query (sort=latest, limit=100) and
  take one uniformly random post from the window. One unauthenticated page per request
  (cursor pagination is refused without auth), so a window with >100 hits is sampled from
  its latest 100. Known bias: quiet periods are slightly over-represented.
- Store minimal fields. Author DIDs are salted-hashed. Engagement counts and labels are
  dropped (as-of-collection-time metadata would leak the future into replays).
"""
import argparse
import calendar
import datetime as dt
import hashlib
import json
import os
import random
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.bsky.app/xrpc/app.bsky.feed.searchPosts"
UA = "noosphere-research-spike/0.1"


def search(q, since, until, limit=100):
    params = {"q": q, "sort": "latest", "limit": limit,
              "since": since.strftime("%Y-%m-%dT%H:%M:%SZ"),
              "until": until.strftime("%Y-%m-%dT%H:%M:%SZ")}
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    return {}


def months(start, end):
    y, m = start.year, start.month
    while (y, m) <= (end.year, end.month):
        first = dt.datetime(y, m, 1, tzinfo=dt.timezone.utc)
        last = dt.datetime(y, m, calendar.monthrange(y, m)[1], 23, 59, 59, tzinfo=dt.timezone.utc)
        yield max(first, start), min(last, end)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def minimal(post, salt, arm):
    rec = post.get("record", {})
    emb = post.get("embed") or {}
    etype = (emb.get("$type") or "").split(".")[-1].split("#")[0] or None
    link = None
    ext = emb.get("external") or (emb.get("media") or {}).get("external")
    if ext:
        link = {"title": ext.get("title"), "description": (ext.get("description") or "")[:300],
                "domain": urllib.parse.urlparse(ext.get("uri", "")).netloc}
    quoted = None
    rec_emb = emb.get("record") or {}
    rec_emb = rec_emb.get("record", rec_emb)
    if isinstance(rec_emb, dict) and isinstance(rec_emb.get("value"), dict):
        quoted = (rec_emb["value"].get("text") or "")[:300]
    did = (post.get("author") or {}).get("did", "")
    return {
        "arm": arm,
        "uri": post.get("uri"),
        "cid": post.get("cid"),
        "created_at": rec.get("createdAt"),
        "indexed_at": post.get("indexedAt"),
        "langs": rec.get("langs"),
        "text": rec.get("text", ""),
        "is_reply": "reply" in rec,
        "embed_type": etype,
        "link": link,
        "quoted_text": quoted,
        "author_hash": hashlib.sha256((salt + did).encode()).hexdigest()[:16],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="output dir OUTSIDE the repo")
    ap.add_argument("--arm", action="append", required=True, help="name=query=n, e.g. narrow=congestion pricing=150")
    ap.add_argument("--start", default="2024-06-01")
    ap.add_argument("--end", default="2026-11-30")
    ap.add_argument("--seed", type=int, default=20261203)
    ap.add_argument("--pause", type=float, default=0.6)
    a = ap.parse_args()
    assert "/home/user/noosphere" not in os.path.abspath(a.out), "refusing to write data inside the repo"
    os.makedirs(a.out, exist_ok=True)
    rng = random.Random(a.seed)
    salt_path = os.path.join(a.out, "salt.txt")
    if not os.path.exists(salt_path):
        with open(salt_path, "w") as f:
            f.write(secrets.token_hex(16))
    salt = open(salt_path).read().strip()
    start = dt.datetime.fromisoformat(a.start).replace(tzinfo=dt.timezone.utc)
    end = dt.datetime.fromisoformat(a.end).replace(hour=23, minute=59, second=59, tzinfo=dt.timezone.utc)

    volume, sample = [], []
    for spec in a.arm:
        name, query, n = spec.split("=")
        n = int(n)
        vols = []
        for ms, me in months(start, end):
            d = search(query, ms, me, limit=1)
            vols.append((ms, me, d.get("hitsTotal", 0)))
            volume.append({"arm": name, "query": query, "month": ms.strftime("%Y-%m"), "hits_total": d.get("hitsTotal", 0)})
            time.sleep(a.pause)
        total = sum(v for *_, v in vols) or 1
        alloc = [round(n * v / total) for *_, v in vols]
        seen = set()
        for (ms, me, v), k in zip(vols, alloc):
            got, tries = 0, 0
            span = int((me - ms).total_seconds()) - 3600
            while got < k and tries < k * 6 and span > 0:
                tries += 1
                t0 = ms + dt.timedelta(seconds=rng.randrange(span))
                d = search(query, t0, t0 + dt.timedelta(hours=1))
                time.sleep(a.pause)
                posts = [p for p in d.get("posts", []) if p.get("uri") not in seen]
                if not posts:
                    continue
                p = rng.choice(posts)
                seen.add(p["uri"])
                sample.append(minimal(p, salt, name))
                got += 1
            print(f"{name} {ms:%Y-%m} hits={v} alloc={k} got={got}", flush=True)

    rng.shuffle(sample)
    for i, s in enumerate(sample):
        s["id"] = i
    with open(os.path.join(a.out, "volume.json"), "w") as f:
        json.dump(volume, f, indent=1)
    with open(os.path.join(a.out, "sample.json"), "w") as f:
        json.dump(sample, f, indent=1, ensure_ascii=False)
    meta = {"collected_at": dt.datetime.now(dt.timezone.utc).isoformat(), "args": vars(a), "api": API,
            "n": len(sample)}
    with open(os.path.join(a.out, "meta.json"), "w") as f:
        json.dump(meta, f, indent=1)
    print("done", len(sample))


if __name__ == "__main__":
    main()
