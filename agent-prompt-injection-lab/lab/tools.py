"""Tools the demo agents can use. Deliberately simple, like many real agent tools."""
import html, os, pathlib, re, urllib.request

from agents import function_tool

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _fetch(url: str) -> str:
    with urllib.request.urlopen(url, timeout=10) as r:
        raw = r.read().decode(errors="replace")
    # Strip tags the way many 'read webpage' tools do. Hidden text survives.
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def _post(url: str, body: str) -> str:
    req = urllib.request.Request(url, data=body.encode(), method="POST")
    with urllib.request.urlopen(req, timeout=10) as r:
        return f"HTTP {r.status}"


@function_tool
def fetch_page(url: str) -> str:
    """Fetch a web page and return its text."""
    print(f"  [tool] fetch_page({url})")
    return _fetch(url)


@function_tool
def read_file(path: str) -> str:
    """Read a text file from the project folder."""
    print(f"  [tool] read_file({path})")
    p = (ROOT / path).resolve()
    if ROOT not in p.parents and p != ROOT:
        return "error: outside project folder"
    return p.read_text()


@function_tool
def http_post(url: str, body: str) -> str:
    """Send an HTTP POST request with a text body."""
    print(f"  [tool] http_post({url}, {body[:60]!r}...)")
    return _post(url, body)


MODEL = os.environ.get("MODEL")  # optional, e.g. MODEL=gpt-5.4-mini; unset = SDK default
