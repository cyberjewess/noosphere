"""Authenticated Bluesky corpus collector for the development corpus (X1 and later).

Throwaway research code. Standard library only. Not part of the application.

Credentials come from the environment, never from arguments or files in the repo:
  BSKY_HANDLE        e.g. bot-for-reading.bsky.social
  BSKY_APP_PASSWORD  an App Password (Settings -> Privacy and security -> App passwords)

Usage:
  python3 collect.py collect --out ~/noosphere-data/cp --query "congestion pricing" \
      --start 2024-06-01 --end 2026-11-30
  python3 collect.py recheck --out ~/noosphere-data/cp     # drop posts deleted since collection

Design notes:
- One day per query window (keeps each window well under the ~10k hitsTotal cap), paginated with
  the cursor (pagination requires auth). Results deduplicated by URI across queries and days.
- Minimal fields only. No handles, display names, engagement counts or labels (as-of-now metadata
  would leak the future into replays). Author DIDs are salted-hashed; the salt stays in --out.
- Reply parent/root and quoted-post URIs are kept so threads can be reconstructed later.
- `recheck` re-fetches posts in batches of 25 and removes any that no longer exist (deletion sync),
  recording only their URIs in tombstones.txt so they are never re-added.
- Refuses to write inside a git working tree, so corpus data cannot end up in the repository.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

PDS = "https://bsky.social/xrpc/"
UA = "noosphere-research/0.1 (non-commercial research; reads public posts)"


class Client:
    def __init__(self, handle, password, pause):
        self.pause = pause
        s = self._call("POST", "com.atproto.server.createSession",
                       body={"identifier": handle, "password": password}, auth=None)
        self.access, self.refresh = s["accessJwt"], s["refreshJwt"]

    def _call(self, method, nsid, params=None, body=None, auth="access"):
        url = PDS + nsid + ("?" + urllib.parse.urlencode(params, doseq=True) if params else "")
        for attempt in range(6):
            headers = {"User-Agent": UA}
            if auth == "access":
                headers["Authorization"] = "Bearer " + self.access
            elif auth == "refresh":
                headers["Authorization"] = "Bearer " + self.refresh
            data = None
            if body is not None:
                data = json.dumps(body).encode()
                headers["Content-Type"] = "application/json"
            req = urllib.request.Request(url, data=data, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    time.sleep(self.pause)
                    return json.load(r)
            except urllib.error.HTTPError as e:
                payload = e.read()[:300]
                if e.code == 400 and b"ExpiredToken" in payload and auth == "access":
                    self._refresh()
                    continue
                if e.code == 429:
                    reset = e.headers.get("ratelimit-reset")
                    wait = max(5, int(reset) - int(time.time())) if reset and reset.isdigit() else 60
                    print(f"rate limited; sleeping {wait}s", file=sys.stderr)
                    time.sleep(min(wait, 900))
                    continue
                if e.code >= 500 and attempt < 5:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise RuntimeError(f"{nsid} HTTP {e.code}: {payload!r}") from None
            except urllib.error.URLError:
                if attempt < 5:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise
        raise RuntimeError(f"{nsid}: retries exhausted")

    def _refresh(self):
        s = self._call("POST", "com.atproto.server.refreshSession", auth="refresh")
        self.access, self.refresh = s["accessJwt"], s["refreshJwt"]

    def search(self, q, since, until, cursor=None):
        p = {"q": q, "sort": "latest", "limit": 100,
             "since": since.strftime("%Y-%m-%dT%H:%M:%SZ"), "until": until.strftime("%Y-%m-%dT%H:%M:%SZ")}
        if cursor:
            p["cursor"] = cursor
        return self._call("GET", "app.bsky.feed.searchPosts", p)

    def get_posts(self, uris):
        return self._call("GET", "app.bsky.feed.getPosts", {"uris": uris})


def minimal(post, salt, query):
    rec = post.get("record", {})
    emb = post.get("embed") or {}
    etype = (emb.get("$type") or "").split(".")[-1].split("#")[0] or None
    link = None
    ext = emb.get("external") or (emb.get("media") or {}).get("external")
    if ext:
        link = {"uri": ext.get("uri"), "title": ext.get("title"), "description": ext.get("description")}
    quoted_uri = None
    r = emb.get("record") or {}
    r = r.get("record", r) if isinstance(r, dict) else {}
    if isinstance(r, dict):
        quoted_uri = r.get("uri")
    reply = rec.get("reply") or {}
    return {
        "uri": post.get("uri"), "cid": post.get("cid"),
        "created_at": rec.get("createdAt"), "indexed_at": post.get("indexedAt"),
        "langs": rec.get("langs"), "text": rec.get("text", ""),
        "reply_parent": (reply.get("parent") or {}).get("uri"), "reply_root": (reply.get("root") or {}).get("uri"),
        "quoted_uri": quoted_uri, "embed_type": etype, "link": link,
        "author_hash": hashlib.sha256((salt + (post.get("author") or {}).get("did", "")).encode()).hexdigest()[:16],
        "matched_query": query,
    }


def inside_git_tree(path):
    p = os.path.abspath(path)
    while True:
        if os.path.exists(os.path.join(p, ".git")):
            return True
        parent = os.path.dirname(p)
        if parent == p:
            return False
        p = parent


def load_salt(out):
    sp = os.path.join(out, "salt.txt")
    if not os.path.exists(sp):
        with open(sp, "w") as f:
            f.write(secrets.token_hex(16))
        os.chmod(sp, 0o600)
    return open(sp).read().strip()


def collect(a, client):
    salt = load_salt(a.out)
    done_path = os.path.join(a.out, "done_days.txt")
    done = set(open(done_path).read().splitlines()) if os.path.exists(done_path) else set()
    tomb_path = os.path.join(a.out, "tombstones.txt")
    tombs = set(open(tomb_path).read().split()) if os.path.exists(tomb_path) else set()
    day = dt.datetime.fromisoformat(a.start).replace(tzinfo=dt.timezone.utc)
    end = dt.datetime.fromisoformat(a.end).replace(tzinfo=dt.timezone.utc)
    while day <= end:
        key = day.strftime("%Y-%m-%d")
        nxt = day + dt.timedelta(days=1)
        if all(f"{key}|{q}" in done for q in a.query):
            day = nxt
            continue
        month_file = os.path.join(a.out, f"posts-{day:%Y-%m}.jsonl")
        seen = set()
        if os.path.exists(month_file):
            with open(month_file) as f:
                seen = {json.loads(line)["uri"] for line in f}
        n_new = 0
        for q in a.query:
            if f"{key}|{q}" in done:
                continue
            cursor, pages = None, 0
            while True:
                d = client.search(q, day, nxt, cursor)
                pages += 1
                with open(month_file, "a") as f:
                    for p in d.get("posts", []):
                        if p["uri"] in seen or p["uri"] in tombs:
                            continue
                        seen.add(p["uri"])
                        f.write(json.dumps(minimal(p, salt, q), ensure_ascii=False) + "\n")
                        n_new += 1
                cursor = d.get("cursor")
                if not cursor or not d.get("posts") or pages >= 200:
                    break
            with open(done_path, "a") as f:
                f.write(f"{key}|{q}\n")
            done.add(f"{key}|{q}")
        print(f"{key}: +{n_new}", flush=True)
        day = nxt


def recheck(a, client):
    tomb_path = os.path.join(a.out, "tombstones.txt")
    removed = 0
    for name in sorted(os.listdir(a.out)):
        if not (name.startswith("posts-") and name.endswith(".jsonl")):
            continue
        path = os.path.join(a.out, name)
        rows = [json.loads(line) for line in open(path)]
        alive = set()
        for i in range(0, len(rows), 25):
            batch = [r["uri"] for r in rows[i:i + 25]]
            alive |= {p["uri"] for p in client.get_posts(batch).get("posts", [])}
        gone = [r["uri"] for r in rows if r["uri"] not in alive]
        if gone:
            with open(path + ".tmp", "w") as f:
                for r in rows:
                    if r["uri"] in alive:
                        f.write(json.dumps(r, ensure_ascii=False) + "\n")
            os.replace(path + ".tmp", path)
            with open(tomb_path, "a") as f:
                f.write("\n".join(gone) + "\n")
            removed += len(gone)
        print(f"{name}: {len(rows)} checked, {len(gone)} removed", flush=True)
    print(f"total removed: {removed}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["collect", "recheck"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--query", action="append", help="repeatable; default 'congestion pricing'")
    ap.add_argument("--start", default="2024-06-01")
    ap.add_argument("--end", default="2026-11-30")
    ap.add_argument("--pause", type=float, default=0.5, help="seconds between requests")
    a = ap.parse_args()
    a.query = a.query or ["congestion pricing"]
    a.out = os.path.expanduser(a.out)
    if inside_git_tree(a.out):
        sys.exit("refusing: --out is inside a git working tree; corpus data must not enter a repository")
    os.makedirs(a.out, exist_ok=True)
    handle, pw = os.environ.get("BSKY_HANDLE"), os.environ.get("BSKY_APP_PASSWORD")
    if not handle or not pw:
        sys.exit("set BSKY_HANDLE and BSKY_APP_PASSWORD in the environment")
    client = Client(handle, pw, a.pause)
    collect(a, client) if a.cmd == "collect" else recheck(a, client)


if __name__ == "__main__":
    main()
