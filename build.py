#!/usr/bin/env python3
"""Сборка HTML-релиза книги «Будущее, которое наступило» из русского релиза.

Источник истины: releases/ru/future-arrived-ru.md
Результат:        releases/ru/future-arrived-ru.html (фирменный стиль книги).

Запуск: python3 build.py

Поддерживает: # H1, ### H3 (подзаголовок), ## H2 (главы), > blockquote,
- списки, --- разделители, **bold**, *italic*. Авторский голос не трогает.
"""
import html
import re
import pathlib

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "releases" / "ru" / "future-arrived-ru.md"
OUT = ROOT / "releases" / "ru" / "future-arrived-ru.html"

HEAD = '''<!DOCTYPE html><html lang="ru"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Будущее, которое наступило</title>
<style>
:root{--bg:#f6f1e7;--card:#fffdf8;--ink:#2b2620;--muted:#8a7e6c;--accent:#9c6b1f;--line:#e6dcc8}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font-family:Georgia,"Spectral",serif;line-height:1.75;font-size:18px}
.wrap{max-width:720px;margin:0 auto;padding:34px 22px 90px}
h1{font-size:30px;line-height:1.2;margin:0 0 6px;text-align:center;letter-spacing:.01em}
h2{font-size:22px;margin:42px 0 14px;color:var(--accent);border-top:1px solid var(--line);padding-top:26px}
h3{font-size:18px;color:var(--muted);text-align:center;font-style:italic;font-weight:400;margin:4px 0 18px;letter-spacing:.18em;text-transform:uppercase}
p{margin:0 0 16px}em{color:#4a4133}strong{color:#1c1812}
blockquote{background:var(--card);border-left:3px solid var(--accent);margin:18px 0;padding:14px 18px;color:#5a5142;font-size:16px;border-radius:0 8px 8px 0}
ul{margin:8px 0 18px;padding-left:22px}li{margin:7px 0}
hr{border:none;text-align:center;margin:30px 0}hr:after{content:"\\2766 \\2042 \\2766";color:var(--accent);letter-spacing:.5em;font-size:14px;opacity:.7}
</style></head><body><div class="wrap">'''

TAIL = "</div></body></html>"


def inline(text):
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text


def build(md):
    out = []
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i].rstrip("\n")
        s = line.strip()
        if not s:
            i += 1
            continue
        if s == "---":
            out.append("<hr>")
        elif s.startswith("### "):
            out.append(f"<h3>{inline(s[4:])}</h3>")
        elif s.startswith("## "):
            out.append(f"<h2>{inline(s[3:])}</h2>")
        elif s.startswith("# "):
            out.append(f"<h1>{inline(s[2:])}</h1>")
        elif s.startswith(">"):
            out.append(f"<blockquote>{inline(s.lstrip('> ').rstrip())}</blockquote>")
        elif s.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(f"<li>{inline(lines[i].strip()[2:])}</li>")
                i += 1
            out.append("<ul>\n" + "\n".join(items) + "\n</ul>")
            continue
        else:
            out.append(f"<p>{inline(s)}</p>")
        i += 1
    return "\n".join(out)


def main():
    md = SRC.read_text(encoding="utf-8")
    OUT.write_text(HEAD + build(md) + TAIL, encoding="utf-8")
    print(f"built {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
