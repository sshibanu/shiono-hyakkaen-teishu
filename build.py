#!/usr/bin/env python3
"""章ごとの Markdown (ch*.md, prologue.md) を 1 枚のスマホ向け HTML に組み立てる。
使い方: python3 build.py [出力先]   → 省略時は同じフォルダに index.html を出力
"""
import html, json, re, pathlib

HERE = pathlib.Path(__file__).parent
SRC = HERE / "chapters"

CHAPTERS = [
    ("prologue", "序", "亭主の語り"),
    ("ch1_origin", "一", "大地の来歴"),
    ("ch2_people", "二", "人の来歴"),
    ("ch3_garden", "三", "庭の誕生"),
    ("ch4_learning", "四", "植物と学び"),
    ("ch5_future", "五", "これから"),
]


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\w)", r"<i>\1</i>", s)
    return s


def md(text):
    """最小限の Markdown → HTML（段落・箇条・番号・表・引用・小見出し）"""
    out, lines, i = [], text.strip("\n").split("\n"), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip() or re.fullmatch(r"\s*-{3,}\s*", ln):
            i += 1
            continue
        if ln.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                head, body = rows[0], rows[1:]
                cls = "stack" if len(head) > 3 else ""
                t = f'<div class="tw"><table class="{cls}"><thead><tr>'
                t += "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                for r in body:
                    t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                out.append(t + "</tbody></table></div>")
            continue
        if re.match(r"\s*([-*]|\d+[.)])\s+", ln):
            ordered = bool(re.match(r"\s*\d+[.)]", ln))
            items = []
            while i < len(lines) and re.match(r"\s*([-*]|\d+[.)])\s+", lines[i]):
                item = re.sub(r"^\s*([-*]|\d+[.)])\s+", "", lines[i].rstrip())
                item = re.sub(r"^\[[ x]\]\s*", "", item)
                items.append(f"<li>{inline(item)}</li>")
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        if ln.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(lines[i].lstrip("> ").rstrip())
                i += 1
            out.append(f"<blockquote>{inline(' '.join(q))}</blockquote>")
            continue
        if re.match(r"#{3,6}\s", ln):
            out.append(f"<h4>{inline(ln.lstrip('#').strip())}</h4>")
            i += 1
            continue
        if ln.startswith("```"):
            i += 1
            buf = []
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre>{html.escape(chr(10).join(buf))}</pre>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"\s*(\||[-*]\s|\d+[.)]\s|>|#|```)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        if para:
            out.append(f"<p>{inline(''.join(para))}</p>")
        else:
            i += 1
    return "\n".join(out)


def split(text, level):
    """'## ' 等で区切って [(title, body)] を返す"""
    pat = re.compile(rf"^{'#' * level}\s+(.+)$", re.M)
    parts, last, title = [], 0, None
    pre = ""
    for m in pat.finditer(text):
        if title is None:
            pre = text[: m.start()]
        else:
            parts.append((title, text[last: m.start()]))
        title, last = m.group(1).strip(), m.end()
    if title is not None:
        parts.append((title, text[last:]))
    else:
        pre = text
    return pre, parts


def parse_chapter(key, num, short):
    p = SRC / f"{key}.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8")
    m = re.search(r"^#\s+(.+)$", text, re.M)
    title = m.group(1).strip() if m else short
    title = re.sub(r"^第\s*[0-9一二三四五]+\s*章\s*", "", title)
    _, h2 = split(text, 2)
    ch = {"key": key, "num": num, "short": short, "title": title, "lead": "", "sections": [], "extras": []}
    for t, body in h2:
        if t.startswith("章の一言"):
            ch["lead"] = md(body)
        elif re.match(r"節\s*\d*\s*[:：]", t):
            name = re.sub(r"^節\s*\d*\s*[:：]\s*(\d+[.．]\s*)?", "", t)
            _, h3 = split(body, 3)
            sec = {"title": name, "talk": "", "points": "", "show": "", "src": "", "conf": "", "other": ""}
            for st, sb in h3:
                if st.startswith("語り"):
                    sec["talk"] = md(sb)
                elif st.startswith("要点"):
                    sec["points"] = md(sb)
                elif st.startswith("庭で"):
                    sec["show"] = md(sb)
                elif st.startswith("出典"):
                    hc = re.search(r"確度[:：]\s*(.+)$", st)
                    ctext = hc.group(1) if hc else " ".join(re.findall(r"確度[:：]\s*([^\n]+)", sb))
                    lv = [l for l in ("高", "中", "要検証") if l in re.sub(r"（[^）]*）", "", ctext) or (l == "要検証" and l in ctext)]
                    sec["conf"] = "・".join(lv)
                    sec["src"] = md(sb) + (f"<p>確度：{inline(hc.group(1))}</p>" if hc else "")
                else:
                    sec["other"] += f"<h4>{inline(st)}</h4>" + md(sb)
            ch["sections"].append(sec)
        else:
            ch["extras"].append({"title": t, "html": md(body)})
    return ch


def build(out=None):
    data = [c for c in (parse_chapter(*x) for x in CHAPTERS) if c]
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    out = pathlib.Path(out) if out else HERE / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(tpl.replace("/*DATA*/[]", payload), encoding="utf-8")
    print("chapters:", [(c["key"], len(c["sections"]), len(c["extras"])) for c in data])


if __name__ == "__main__":
    import sys
    build(sys.argv[1] if len(sys.argv) > 1 else None)
