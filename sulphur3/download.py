import sys, urllib.request
url, start, end, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
headers = {}
if end >= 0:
    headers["Range"] = f"bytes={start}-{end}"
req = urllib.request.Request(url, headers=headers)
written = 0
with urllib.request.urlopen(req) as r, open(out, "wb") as f:
    while True:
        b = r.read(1 << 20)
        if not b:
            break
        f.write(b)
        written += len(b)
expected = end - start + 1 if end >= 0 else None
if expected is not None and written != expected:
    raise SystemExit(f"size mismatch: got {written}, expected {expected}")
print(f"{out}: {written} bytes")
