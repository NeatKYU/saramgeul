"""Excalidraw 그림 미리보기 — `.excalidraw.md` 를 SVG 로 대충 그리고(손그림 느낌 없음), 크롬이 있으면 PNG 로 찍는다.

    python3 preview.py <그림.excalidraw.md 또는 폴더> [--out 미리보기폴더]

PNG 를 Read 도구로 열어 글 넘침·겹침·화살표 위치를 눈으로 확인한 뒤 노트에 넣는다.
분홍 테두리는 글 상자 어림 크기다(실제 그림에는 없다).
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
]


def find_chrome():
    for c in CHROME_CANDIDATES:
        if os.path.isabs(c) and os.path.exists(c):
            return c
        if not os.path.isabs(c) and shutil.which(c):
            return shutil.which(c)
    return None


def load(path):
    s = open(path, encoding="utf-8").read()
    m = re.search(r"```json\n(.*)\n```", s, re.S)
    if not m:
        raise SystemExit(f"{path}: 압축 안 한 json 블록이 없다(플러그인이 다시 저장해 compressed-json 이면 미리보기 불가)")
    return json.loads(m.group(1))["elements"]


def to_svg(els, width_px=1800):
    xs, ys = [], []
    for e in els:
        xs += [e["x"], e["x"] + e["width"]]
        ys += [e["y"], e["y"] + e["height"]]
    minx, miny = min(xs) - 20, min(ys) - 20
    W, H = max(xs) - minx + 20, max(ys) - miny + 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width_px}" height="{width_px * H / W:.0f}" '
           f'viewBox="{minx} {miny} {W} {H}"><rect x="{minx}" y="{miny}" width="{W}" height="{H}" fill="white"/>']
    for e in els:
        st = e["strokeColor"]
        bg = e["backgroundColor"] if e["backgroundColor"] != "transparent" else "none"
        dash = ' stroke-dasharray="8 6"' if e["strokeStyle"] == "dashed" else ""
        sw = e.get("strokeWidth", 2)
        t = e["type"]
        if t == "rectangle":
            out.append(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["width"]}" height="{e["height"]}" rx="10" '
                       f'fill="{bg}" stroke="{st}" stroke-width="{sw}"{dash}/>')
        elif t == "ellipse":
            out.append(f'<ellipse cx="{e["x"] + e["width"] / 2}" cy="{e["y"] + e["height"] / 2}" '
                       f'rx="{e["width"] / 2}" ry="{e["height"] / 2}" fill="{bg}" stroke="{st}" stroke-width="{sw}"/>')
        elif t == "diamond":
            x, y, w, h = e["x"], e["y"], e["width"], e["height"]
            out.append(f'<polygon points="{x + w / 2},{y} {x + w},{y + h / 2} {x + w / 2},{y + h} {x},{y + h / 2}" '
                       f'fill="{bg}" stroke="{st}" stroke-width="{sw}"/>')
        elif t in ("arrow", "line"):
            pts = " ".join(f'{e["x"] + p[0]},{e["y"] + p[1]}' for p in e["points"])
            out.append(f'<polyline points="{pts}" fill="none" stroke="{st}" stroke-width="{sw}"{dash}/>')
            if e.get("endArrowhead"):
                p = e["points"][-1]
                out.append(f'<circle cx="{e["x"] + p[0]}" cy="{e["y"] + p[1]}" r="5" fill="{st}"/>')
        elif t == "text":
            fs = e["fontSize"]
            align = e.get("textAlign", "left")
            ax = {"left": e["x"], "center": e["x"] + e["width"] / 2, "right": e["x"] + e["width"]}[align]
            anchor = {"left": "start", "center": "middle", "right": "end"}[align]
            for i, line in enumerate(e["text"].split("\n")):
                out.append(f'<text x="{ax}" y="{e["y"] + fs * 1.25 * i + fs}" font-size="{fs}" text-anchor="{anchor}" '
                           f'font-family="Apple SD Gothic Neo, Noto Sans KR, sans-serif" fill="{st}">{html.escape(line)}</text>')
            out.append(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["width"]}" height="{e["height"]}" fill="none" '
                       f'stroke="#ff00ff" stroke-width="0.6" opacity="0.35"/>')
    out.append("</svg>")
    return "\n".join(out), int(width_px * H / W)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--out", default=None, help="미리보기를 둘 폴더(기본: 임시 폴더 아래 excalidraw-preview)")
    a = ap.parse_args()
    files = [a.target] if a.target.endswith(".excalidraw.md") else [
        os.path.join(a.target, f) for f in sorted(os.listdir(a.target)) if f.endswith(".excalidraw.md")]
    out = a.out or os.path.join(os.environ.get("TMPDIR", "/tmp"), "excalidraw-preview")
    os.makedirs(out, exist_ok=True)
    chrome = find_chrome()
    for f in files:
        name = os.path.basename(f)[: -len(".excalidraw.md")]
        svg, h = to_svg(load(f))
        svg_path = os.path.join(out, name + ".svg")
        open(svg_path, "w", encoding="utf-8").write(svg)
        if chrome:
            png = os.path.join(out, name + ".png")
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=1", f"--screenshot={png}", f"--window-size=1800,{h + 10}",
                            "file://" + os.path.abspath(svg_path)], capture_output=True)
            print(png if os.path.exists(png) else svg_path)
        else:
            print(svg_path, "(크롬이 없어 PNG 는 못 찍음)")


if __name__ == "__main__":
    sys.exit(main())
