"""만든 사이트를 공개 전에 검사한다: 지켜야 할 주소, 깨진 내부 링크와 그림."""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

root, base = Path(sys.argv[1]), "https://woojinflow.github.io"


def exists(path):
    p = root / unquote(path).lstrip("/")
    return (p / "index.html").is_file() if path.endswith("/") else p.is_file()


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src", "data-zoom-src") and v:
                self.found.append(v.strip())
            if k == "srcset" and v:
                self.found += [x.split()[0] for x in v.split(", ") if x.strip()]


bad = [f"없어진 주소: {u}" for u in Path(sys.argv[2]).read_text("utf-8").split("\n") if u and not exists(u)]
count = 0
for page in root.rglob("*.html"):
    here = f"{base}/{page.relative_to(root).as_posix()}"
    parser = Links()
    parser.feed(page.read_text("utf-8"))
    for link in parser.found:
        url = urlsplit(urljoin(here, link))
        if f"{url.scheme}://{url.netloc}" != base:
            continue
        count += 1
        if not exists(url.path or "/"):
            bad.append(f"깨진 링크: {page.relative_to(root)} -> {link}")
print(f"내부 링크 {count}개 확인")
if bad:
    print("\n".join(sorted(set(bad))))
    sys.exit(1)
