import json, logging, os
from pathlib import Path
logger = logging.getLogger(__name__)
BASE_DIR = Path(__file__).resolve().parent
try:
    from dotenv import load_dotenv
    load_dotenv(BASE_DIR / ".env")
except ImportError:
    pass
CONFIG_JSON_PATH = BASE_DIR / "config.json"
_RAW = json.load(open(CONFIG_JSON_PATH, encoding="utf-8")) if CONFIG_JSON_PATH.exists() else {}
def _env(k, d="", warn=False):
    v = os.getenv(k, "").strip()
    if not v:
        if warn: logger.warning(f"Warning: {k} is not set. Falling back to default/config.json.")
        return d
    return v
SITE_URL = _env("SITE_URL", _RAW.get("site_url", ""), warn=True)
SITE_NAME = _env("SITE_NAME", _RAW.get("site_name", ""))
SITE_LOGO = _env("SITE_LOGO", _RAW.get("site_logo", ""))
SITE_DESC = _env("SITE_DESC", _RAW.get("site_desc", ""))
AREA_NAME = _env("AREA_NAME", _RAW.get("area_name", ""))
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
OPENROUTER_API_URL = os.getenv("OPENROUTER_API_URL", "").strip()
OPENROUTER_MODELS = os.getenv("OPENROUTER_MODELS", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "").strip()
ARTICLES_DIR = str(BASE_DIR / os.getenv("ARTICLES_DIR", "articles"))
DB_PATH = str(BASE_DIR / os.getenv("DB_PATH", "articles_db.json"))
DOCS_DIR = str(BASE_DIR / os.getenv("DOCS_DIR", "docs"))
DICT_1 = _RAW.get("dict_1", {})
DICT_2 = _RAW.get("dict_2", {})
AGENTS = _RAW.get("agents", {})
TAGS_LIST = _RAW.get("tags", [])
AUTHOR_PROFILE = _RAW.get("author_profile") or {"name": _RAW.get("admin_name", ""), "bio": _RAW.get("admin_bio", ""), "contact_url": _RAW.get("contact_url", "")}
def ensure_directories():
    os.makedirs(ARTICLES_DIR, exist_ok=True)
    os.makedirs(DOCS_DIR, exist_ok=True)
    for d in (DICT_1, DICT_2):
        p = os.path.dirname(str(BASE_DIR / d.get("db_file", ""))) if d.get("db_file") else ""
        if p: os.makedirs(p, exist_ok=True)
