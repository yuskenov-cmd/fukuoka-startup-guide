import os, json, urllib.request
import generate

def load_env_file(path):
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

load_env_file(r"C:\github\cms-demo-sandbox\.env")
SUPABASE_URL = os.getenv("SUPABASE_URL", "").rstrip("/")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")
TABLE_NAME = os.getenv("ARTICLE_TABLE", "startup_articles")

def sync_from_supabase():
    url = f"{SUPABASE_URL}/rest/v1/{TABLE_NAME}?manual_edit=eq.true&order=created_at.asc"
    req = urllib.request.Request(url, headers={"apikey": SUPABASE_KEY, "Authorization": f"Bearer {SUPABASE_KEY}"})
    with urllib.request.urlopen(req, timeout=20) as res:
        rows = json.loads(res.read().decode("utf-8"))
    articles = []
    for idx, r in enumerate(rows, start=1):
        d = (r.get("created_at") or "2026-12-26")[:10]
        articles.append({"title": r.get("title", ""), "date": d, "path": f"articles/{d}-{idx}.html", "category": r.get("category", "創業支援"), "meta_description": r.get("title", "")[:110], "tags": [r.get("category", "創業支援"), "福岡市"], "manual_edit": True, "body_html": r.get("content_html", ""), "faq": []})
    open("articles_db.json", "w", encoding="utf-8").write(json.dumps(articles, ensure_ascii=False, indent=2))
    print(f"[Sync OK] 同期記事数: {len(articles)}件")
    import glob; [os.remove(f) for f in glob.glob("docs/articles/*.html")]; generate.run_rebuild()
    print("[Build OK] docs/ のHTML生成が完了しました！")

    import glob
    ng = ["転職", "求人", "在職", "面接", "年収", "キャリア"]
    hits = [(f, w) for f in glob.glob("docs/**/*.html", recursive=True) for w in ng if w in open(f, encoding="utf-8").read()]
    print("[QA Audit] PASS (0 hits)" if not hits else f"[QA Audit WARNING] {hits}")

if __name__ == "__main__":
    sync_from_supabase()

# [ENV_OVERRIDE_SITE_URL]
import os as _os
if _os.getenv("SITE_URL"):
    SITE_URL = _os.getenv("SITE_URL").rstrip("/")
else:
    print("Warning: SITE_URL is not set. Falling back to config.json.")
