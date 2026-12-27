import glob, os, sys
files = sorted([p for p in glob.glob("docs/**/*.html", recursive=True) + ["docs/sitemap.xml"] if os.path.exists(p) and "google" not in p])
sections = []
for p in files:
    txt = open(p, encoding="utf-8").read()
    if len(txt.strip()) < 50:
        print("ERROR: Empty or broken file:", p)
        sys.exit(1)
    sections.append("=== " + p + " ===\n" + txt)
out = "\n\n".join(sections)
ng = ["転職者", "求職者", "office-office-dict.html", "保証料率0%"]
found_ng = [w for w in ng if w in out]
if found_ng:
    print("ERROR: NG words detected:", found_ng)
    sys.exit(1)
open("audit_bundle.txt", "w", encoding="utf-8").write(out)
print("DONE_READY_FOR_AUDIT: files=" + str(len(files)) + ", chars=" + str(len(out)))
