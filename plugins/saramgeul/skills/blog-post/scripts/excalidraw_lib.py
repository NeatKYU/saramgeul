"""Excalidraw 그림을 코드로 만든다 — 옵시디언 Excalidraw 플러그인(2.x)이 여는 `.excalidraw.md` 파일.

사용법 (그림 스크립트 하나에 그림 여러 장):

    import sys; sys.path.insert(0, "<이 폴더>")
    from excalidraw_lib import Drawing, C

    d = Drawing()
    d.text(40, 0, "제목", size=32)
    d.box(40, 80, 300, 70, "상자 안 글\\n두 줄도 된다", size=20, bg=C["blueBg"], stroke=C["blue"])
    d.arrow([(345, 115), (395, 115)])
    d.save("/노트폴더/그림/1 무엇이 느렸나.excalidraw.md")

좌표는 픽셀, (0,0) 이 왼쪽 위. 글자 폭은 어림값이라 box() 가 넘칠 것 같으면 경고를 찍는다.
"""
import json
import os
import random
import string
import time
import unicodedata

random.seed(time.time_ns())
NOW = int(time.time() * 1000)
HERE = os.path.dirname(os.path.abspath(__file__))

C = {
    "ink": "#1e1e1e", "grey": "#868e96", "line": "#adb5bd",
    "blue": "#1971c2", "blueBg": "#d0ebff", "green": "#2f9e44", "greenBg": "#d3f9d8",
    "red": "#e03131", "redBg": "#ffe3e3", "orange": "#e8590c", "orangeBg": "#fff4e6",
    "yellowBg": "#fff9db", "violet": "#6741d9", "violetBg": "#e5dbff", "greyBg": "#f1f3f5",
}

_INDEX_DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def _id():
    return "".join(random.choice(string.ascii_letters + string.digits) for _ in range(8))


def _base(kind, x, y, w, h, **kw):
    return {
        "id": _id(), "type": kind, "x": x, "y": y, "width": w, "height": h, "angle": 0,
        "strokeColor": kw.get("stroke", C["ink"]), "backgroundColor": kw.get("bg", "transparent"),
        "fillStyle": "solid", "strokeWidth": kw.get("sw", 2), "strokeStyle": kw.get("style", "solid"),
        "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
        "roundness": kw.get("roundness", {"type": 3}), "seed": random.randint(1, 2**31 - 1),
        "version": 2, "versionNonce": random.randint(1, 2**31 - 1), "isDeleted": False,
        "boundElements": [], "updated": NOW, "link": None, "locked": False,
    }


def text_width(line, size):
    """글자 폭 어림값 — 한글·한자 1em, 공백 0.32em, 나머지 0.56em."""
    w = 0.0
    for ch in line:
        if unicodedata.east_asian_width(ch) in ("W", "F"):
            w += size * 1.0
        elif ch == " ":
            w += size * 0.32
        else:
            w += size * 0.56
    return w


class Drawing:
    def __init__(self):
        self.els = []

    def rect(self, x, y, w, h, bg="transparent", stroke=C["ink"], style="solid", sw=2):
        self.els.append(_base("rectangle", x, y, w, h, bg=bg, stroke=stroke, style=style, sw=sw))

    def ellipse(self, x, y, w, h, bg="transparent", stroke=C["ink"]):
        self.els.append(_base("ellipse", x, y, w, h, bg=bg, stroke=stroke))

    def diamond(self, x, y, w, h, bg="transparent", stroke=C["ink"]):
        self.els.append(_base("diamond", x, y, w, h, bg=bg, stroke=stroke, roundness={"type": 2}))

    def text(self, x, y, s, size=20, color=C["ink"], align="left"):
        """align="center" 이면 x 가 가운데 기준."""
        lines = s.split("\n")
        w = max(text_width(l, size) for l in lines)
        h = len(lines) * size * 1.25
        if align == "center":
            x = x - w / 2
        e = _base("text", x, y, w, h, stroke=color, roundness=None)
        e.update({
            "text": s, "originalText": s, "fontSize": size, "fontFamily": 5, "textAlign": align,
            "verticalAlign": "top", "containerId": None, "autoResize": True, "lineHeight": 1.25,
        })
        self.els.append(e)
        return w, h

    def box(self, x, y, w, h, s, size=20, bg=C["greyBg"], stroke=C["ink"], color=C["ink"], style="solid"):
        """글이 가운데 오는 상자. 글이 넘칠 것 같으면 경고."""
        lines = s.split("\n")
        tw = max(text_width(l, size) for l in lines)
        th = len(lines) * size * 1.25
        if tw > w - 16 or th > h - 8:
            print(f"  ⚠ 상자 넘침 {tw:.0f}x{th:.0f} > {w}x{h}: {lines[0][:30]}")
        self.rect(x, y, w, h, bg=bg, stroke=stroke, style=style)
        self.text(x + w / 2, y + (h - th) / 2, s, size=size, color=color, align="center")

    def arrow(self, pts, color=C["ink"], style="solid", head="arrow", sw=2):
        x0, y0 = pts[0]
        rel = [[px - x0, py - y0] for px, py in pts]
        xs = [p[0] for p in rel]
        ys = [p[1] for p in rel]
        e = _base("arrow", x0, y0, max(xs) - min(xs), max(ys) - min(ys), stroke=color, style=style,
                  sw=sw, roundness={"type": 2})
        e.update({"points": rel, "lastCommittedPoint": None, "startBinding": None, "endBinding": None,
                  "startArrowhead": None, "endArrowhead": head, "elbowed": False})
        self.els.append(e)

    def line(self, pts, color=C["line"], style="solid", sw=2):
        self.arrow(pts, color=color, style=style, head=None, sw=sw)

    def _normalize(self):
        """플러그인이 저장할 때 채우는 칸(index·rawText·hasTextLink)을 미리 채워 저장본과 모양을 맞춘다."""
        D = _INDEX_DIGITS
        for i, e in enumerate(self.els):
            e["index"] = "a" + D[i] if i < 62 else "b" + D[(i - 62) // 62] + D[(i - 62) % 62]
            e["hasTextLink"] = False
            if e["type"] == "text":
                e["rawText"] = e["text"]

    def save(self, path):
        """path 는 `….excalidraw.md` 로 끝나야 한다. 옵시디언에서 `![[그림/이름.excalidraw]]` 로 끼운다."""
        if not path.endswith(".excalidraw.md"):
            raise ValueError("파일 이름은 .excalidraw.md 로 끝나야 한다: " + path)
        name_bytes = len(unicodedata.normalize("NFD", os.path.basename(path)).encode())
        if name_bytes > 240:
            raise ValueError(f"파일 이름이 너무 길다({name_bytes}바이트, macOS 는 한글을 풀어 255바이트에서 자른다)")
        self._normalize()
        with open(os.path.join(HERE, "appstate.json"), encoding="utf-8") as f:
            app_state = json.load(f)
        data = {
            "type": "excalidraw", "version": 2,
            "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.25.0",
            "elements": self.els, "appState": app_state, "files": {},
        }
        texts = "\n".join(f"{e['text']} ^{e['id']}\n" for e in self.els if e["type"] == "text")
        body = (
            "---\n\nexcalidraw-plugin: parsed\ntags: [excalidraw]\n\n---\n"
            "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==\n\n\n"
            "# Excalidraw Data\n\n## Text Elements\n" + texts + "\n%%\n## Drawing\n```json\n"
            + json.dumps(data, ensure_ascii=False, indent=1) + "\n```\n%%"
        )
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(body)
        return path
