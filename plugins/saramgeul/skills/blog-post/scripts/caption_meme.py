"""짤 템플릿의 빈 칸에 글을 얹는다 — 헤드리스 크롬으로 그려 PNG(맥이면 JPG)로 저장.

    python3 caption_meme.py <원본그림> <저장할파일.jpg> --box 0,0,1893,760 \
        --line "나: 회원 목록을 모달 열 때 받게 바꿈" --line "지운 멤버: 되살아남" --line "나:"

--box 는 원본 픽셀 기준 x,y,너비,높이 (글을 넣을 빈 칸). 먼저 원본을 Read 로 열어 빈 칸 위치를 확인한다.
--size 로 글자 크기(원본 픽셀 기준)를 정한다. 기본은 빈 칸 높이에 맞춰 자동.

그림 위 아무 데나 이름표를 붙이는 짤(Is This A Pigeon 처럼 사람·물건에 이름을 붙이는 형식)은 --label 을 여러 번 준다.
흰 글씨에 검은 테두리(짤 글씨체)로, x,y 는 글 상자 가운데, 줄바꿈은 \\n.
값은 원본 픽셀이거나 % — x·크기는 그림 너비, y 는 그림 높이 기준 (references/meme-catalog.md 의 좌표가 % 다).

    python3 caption_meme.py pigeon.jpg out.jpg \
        --label "380,1080,120,React 19" --label "1330,560,72,스크롤 한참 아래\\n지도.png" \
        --label "793,1330,84,이거 미리 받아 둘 중요한 그림인가?"
    python3 caption_meme.py spiderman.jpg out.jpg --label "25%,88%,6%,아이폰" --label "75%,88%,6%,갤럭시"
"""
import argparse
import html
import os
import shutil
import subprocess
import sys
import tempfile

from preview import find_chrome


def image_size(path):
    if shutil.which("sips"):
        out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True).stdout
        w = int(out.split("pixelWidth:")[1].split()[0])
        h = int(out.split("pixelHeight:")[1].split()[0])
        return w, h
    raise SystemExit("그림 크기를 못 읽음(sips 없음) — --width --height 를 직접 주세요")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--box", help="x,y,w,h (원본 픽셀) — 빈 칸에 글을 채울 때")
    ap.add_argument("--line", action="append", default=[])
    ap.add_argument("--label", action="append", default=[], help="x,y,크기,글 — 그림 위 이름표(가운데 기준)")
    ap.add_argument("--size", type=int, default=0)
    ap.add_argument("--align", default="left", choices=["left", "center"])
    ap.add_argument("--width", type=int, default=0)
    ap.add_argument("--height", type=int, default=0)
    ap.add_argument("--resize", type=int, default=900, help="저장할 때 긴 변 픽셀(0=그대로)")
    ap.add_argument("--plain", action="store_true", help="--label 을 테두리 없는 검은 글씨로 (흰 칸·밝은 판 위에 쓸 때)")
    a = ap.parse_args()

    w, h = (a.width, a.height) if a.width and a.height else image_size(a.src)
    if not a.box and not a.label:
        raise SystemExit("--box(+--line) 이나 --label 중 하나는 있어야 한다")
    box_html = ""
    if a.box:
        bx, by, bw, bh = [int(v) for v in a.box.split(",")]
        size = a.size or max(24, min(int(bh / (max(len(a.line), 1) * 1.45 + 1)), int(bw / 22)))
        lines = "".join(f"<div>{html.escape(l)}</div>" for l in a.line)
        box_html = (f'<div class="c" style="left:{bx + size}px;top:{by}px;width:{bw - 2 * size}px;height:{bh}px;'
                    f'font-size:{size}px;text-align:{a.align}">{lines}</div>')
    def px(v, base):
        """「50%」면 base 의 50%, 아니면 픽셀."""
        v = v.strip()
        return float(v[:-1]) * base / 100 if v.endswith("%") else float(v)

    label_html = ""
    for lab in a.label:
        lx, ly, ls, text = lab.split(",", 3)
        lx, ly, ls = px(lx, w), px(ly, h), px(ls, w)
        inner = "<br>".join(html.escape(t) for t in text.split("\\n"))
        label_html += (f'<div class="l" style="left:{int(lx)}px;top:{int(ly)}px;font-size:{int(ls)}px">{inner}</div>')
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;background:#fff}}
.w{{position:relative;width:{w}px;height:{h}px}}
.w img{{display:block;width:{w}px;height:{h}px}}
.c{{position:absolute;display:flex;flex-direction:column;justify-content:center;
font-family:'Apple SD Gothic Neo','Noto Sans KR',sans-serif;font-weight:700;line-height:1.42;color:#111;letter-spacing:-0.01em}}
.l{{position:absolute;transform:translate(-50%,-50%);white-space:nowrap;text-align:center;line-height:1.15;
font-family:'Apple SD Gothic Neo','Noto Sans KR',sans-serif;font-weight:800;color:#fff;letter-spacing:-0.01em;
{"color:#111;font-weight:700;" if a.plain else "text-shadow:" + ",".join(f"{dx}px {dy}px 0 #000" for dx in (-5,-3,0,3,5) for dy in (-5,-3,0,3,5)) + ";"}}}
</style></head><body><div class="w"><img src="file://{os.path.abspath(a.src)}">{box_html}{label_html}</div></body></html>"""
    chrome = find_chrome()
    if not chrome:
        raise SystemExit("크롬이 없어 그릴 수 없음")
    tmp = tempfile.mkdtemp()
    page_path = os.path.join(tmp, "meme.html")
    png = os.path.join(tmp, "meme.png")
    open(page_path, "w", encoding="utf-8").write(page)
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--allow-file-access-from-files", f"--screenshot={png}", f"--window-size={w},{h}",
                    "file://" + page_path], capture_output=True)
    if not os.path.exists(png):
        raise SystemExit("크롬 캡처 실패")
    os.makedirs(os.path.dirname(os.path.abspath(a.dst)), exist_ok=True)
    if shutil.which("sips") and a.dst.lower().endswith((".jpg", ".jpeg")):
        args = ["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82"]
        if a.resize:
            args += ["-Z", str(a.resize)]
        subprocess.run(args + [png, "--out", a.dst], capture_output=True)
    else:
        shutil.copyfile(png, a.dst)
    print(a.dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
