"""sitediff.py <built> <live> : compare every file; ignore lastmod dates in sitemap."""
import os, sys, re, filecmp
A, B = sys.argv[1], sys.argv[2]
def files(root):
    out = set()
    for d, ds, fs in os.walk(root):
        if ".git" in d.split(os.sep): continue
        for f in fs: out.add(os.path.relpath(os.path.join(d, f), root))
    return out
fa, fb = files(A), files(B)
print("only built:", sorted(fa - fb)[:20], len(fa - fb)); print("only live:", sorted(fb - fa)[:20], len(fb - fa))
same, diff = 0, []
for f in sorted(fa & fb):
    if f.startswith("assets/"):
        if not filecmp.cmp(os.path.join(A, f), os.path.join(B, f), shallow=False): diff.append((f, -1))
        else: same += 1
        continue
    a = open(os.path.join(A, f), "rb").read(); b = open(os.path.join(B, f), "rb").read()
    if f == "sitemap.xml":
        a = re.sub(rb"<lastmod>[^<]*</lastmod>", b"", a); b = re.sub(rb"<lastmod>[^<]*</lastmod>", b"", b)
    if a == b: same += 1
    else: diff.append((f, abs(len(a) - len(b))))
print("identical:", same, "different:", len(diff))
for f, n in diff[:60]: print(" ", f, n)
