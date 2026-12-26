#!/usr/bin/env python3
"""Range downloader for baked-model image builds. Stdlib only (no curl/aria2).

Usage: download.py URL START END OUT [--connections N] [--retries N]
  START/END: inclusive byte range; END=-1 means "to end of file"
             (size resolved via HEAD; falls back to single connection).
Features: multi-connection parallel sub-ranges, per-connection resume
on retry (Range continuation), exponential backoff, size verification,
progress log. Writes directly at file offsets (no temp part files).
"""
import argparse
import os
import sys
import threading
import time
import urllib.error
import urllib.request

CHUNK = 1 << 20
UA = {"User-Agent": "Mozilla/5.0 (sulphur3-image-build)"}
_lock = threading.Lock()
_done = 0
_total = 0
_t0 = time.time()
_last_log = 0.0


def log_progress(force=False):
    global _last_log
    now = time.time()
    if not force and now - _last_log < 30:
        return
    _last_log = now
    pct = (_done * 100.0 / _total) if _total else 0.0
    rate = _done / max(now - _t0, 0.001) / 1e6
    print(f"  {_done/1e9:.2f}/{_total/1e9:.2f} GB ({pct:.1f}%) "
          f"avg {rate:.1f} MB/s elapsed {now-_t0:.0f}s", flush=True)


def head_size(url):
    req = urllib.request.Request(url, method="HEAD", headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        n = r.headers.get("Content-Length")
        return int(n) if n else None


def fetch_range(url, start, end, out, retries):
    """Download bytes [start, end] inclusive into out at offset start-ORIGIN.

    ORIGIN is set via closure attribute on the function by main().
    Resumes from already-written bytes on each retry.
    """
    global _done
    origin = fetch_range.origin
    written = 0
    want = end - start + 1
    attempt = 0
    while written < want:
        attempt += 1
        cur = start + written
        headers = dict(UA)
        headers["Range"] = f"bytes={cur}-{end}"
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=120) as r:
                if r.status == 200 and cur > 0:
                    raise IOError("server ignored Range header")
                with open(out, "r+b") as f:
                    f.seek(cur - origin)
                    while written < want:
                        b = r.read(min(CHUNK, want - written))
                        if not b:
                            break
                        f.write(b)
                        written += len(b)
                        with _lock:
                            _done += len(b)
                            log_progress()
            if written < want:
                raise IOError(f"short read: {written}/{want}")
        except Exception as e:  # noqa: BLE001 - retry any transient failure
            if attempt > retries:
                raise SystemExit(
                    f"FAILED {url} bytes {start}-{end} after {attempt} "
                    f"attempts ({written}/{want} bytes): {e}")
            wait = min(60, 2 ** attempt)
            print(f"  retry {attempt} for bytes {start}-{end} "
                  f"at {written}/{want}: {e}; wait {wait}s", flush=True)
            time.sleep(wait)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("start", type=int)
    ap.add_argument("end", type=int)
    ap.add_argument("out")
    ap.add_argument("--connections", type=int, default=4)
    ap.add_argument("--retries", type=int, default=8)
    a = ap.parse_args()

    start, end = a.start, a.end
    if end < 0:
        size = head_size(a.url)
        if size is None:
            print("HEAD gave no Content-Length; single-connection fallback",
                  flush=True)
            end = None
        else:
            end = size - 1
    if end is None:  # unknown size: stream whole file, no resume
        req = urllib.request.Request(a.url, headers=UA)
        n = 0
        with urllib.request.urlopen(req, timeout=120) as r, \
                open(a.out, "wb") as f:
            while True:
                b = r.read(CHUNK)
                if not b:
                    break
                f.write(b)
                n += len(b)
        print(f"{a.out}: {n} bytes (unverified size)", flush=True)
        return

    total = end - start + 1
    global _total
    _total = total
    fetch_range.origin = start
    # Preallocate so parallel writers can seek freely.
    with open(a.out, "wb") as f:
        f.truncate(total)

    conns = max(1, min(a.connections, total // (8 << 20) or 1))
    bounds = []
    step = (total + conns - 1) // conns
    for i in range(conns):
        s = start + i * step
        e = min(end, s + step - 1)
        if s <= e:
            bounds.append((s, e))
    print(f"{a.out}: {total} bytes, {len(bounds)} connection(s), "
          f"range {start}-{end}", flush=True)

    errors = []

    def worker(s, e):
        try:
            fetch_range(a.url, s, e, a.out, a.retries)
        except BaseException as exc:  # noqa: BLE001
            errors.append(exc)

    threads = [threading.Thread(target=worker, args=b) for b in bounds]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    if errors:
        raise SystemExit(str(errors[0]))

    actual = os.path.getsize(a.out)
    if actual != total:
        raise SystemExit(f"size mismatch: got {actual}, expected {total}")
    log_progress(force=True)
    print(f"{a.out}: {actual} bytes OK in {time.time()-_t0:.0f}s",
          flush=True)


if __name__ == "__main__":
    main()
