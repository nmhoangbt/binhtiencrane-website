"""Usage: hdiff.py <built dist> <live dist> <page path> [context]  — diff two pages, one tag/text per line."""
import sys, re, difflib, html, json
def norm(p):
    s = open(p, encoding="utf-8").read()
    # pretty-print JSON-LD so schema diffs are readable
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', lambda m: m.group(1) + "\n" + json.dumps(json.loads(m.group(2)), ensure_ascii=False, indent=0) + "\n" + m.group(3), s, flags=re.S)
    s = re.sub(r'(<script type="application/json" id="pmap-data">)(.*?)(</script>)', lambda m: m.group(1) + "\n" + json.dumps(json.loads(m.group(2)), ensure_ascii=False, indent=0) + "\n" + m.group(3), s, flags=re.S)
    s = re.sub(r">\s*<", ">\n<", s)
    s = re.sub(r"(<[^>]+>)", r"\n\1\n", s)
    return [l.strip() for l in s.split("\n") if l.strip()]
a, b, page = sys.argv[1], sys.argv[2], sys.argv[3]
n = int(sys.argv[4]) if len(sys.argv) > 4 else 1
A, B = norm(f"{a}/{page}/index.html" if page else f"{a}/index.html"), norm(f"{b}/{page}/index.html" if page else f"{b}/index.html")
d = list(difflib.unified_diff(A, B, "built", "live", n=n, lineterm=""))
print("\n".join(d) if d else "IDENTICAL")
