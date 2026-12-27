import glob, os, sys, time
if os.path.exists("audit_bundle.txt"):
    print("BLOCKED: audit_bundle.txt must be deleted before push.")
    sys.exit(1)
now = time.time()
valid = [p for p in glob.glob("qa-audit-report-*.md") if (now - os.path.getmtime(p)) <= 86400 and "合格" in open(p, encoding="utf-8").read()]
if not valid:
    print("BLOCKED: No valid QA audit report within 24 hours (qa-audit-report-*.md).")
    sys.exit(1)
print("AUDIT_GATE_PASSED:", valid[-1])
