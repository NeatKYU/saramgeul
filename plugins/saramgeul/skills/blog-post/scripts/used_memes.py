"""저장소(옵시디언 볼트 등)에서 이미 쓴 짤을 찾는다 — 새 글에서는 여기 나온 짤을 피한다.

    python3 used_memes.py <폴더> [<폴더> ...]

글이 있는 폴더들을 준다(예: 옵시디언 저장소의 글 폴더 두세 개). 저장소 맨 위 폴더를 통째로 주면 맨 위의 낱개 파일
(토큰·키 메모가 흔히 있다)은 읽지 않고 하위 폴더만 본다. iCloud 가 내려받지 않은 파일(dataless)은 열지 않는다
— 열면 내려받기를 기다리며 멈춘다.

찾는 것:
- 짤 파일 이름 규칙 `짤 <slug> <설명>.jpg` 의 slug (slug 는 references/meme-catalog.md 의 영문 이름)
- 글 속 원격 짤 주소 `https://i.imgflip.com/<id>.jpg` → 사전의 slug 로 바꿔 보여 준다
"""
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))


def catalog():
    """meme-catalog.md 표에서 (slug, imgflip id) 를 읽는다."""
    path = os.path.join(HERE, "..", "references", "meme-catalog.md")
    by_id = {}
    slugs = set()
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*`([a-z0-9-]+)`\s*\|.*?i\.imgflip\.com/([A-Za-z0-9]+)\.", line)
        if m:
            slugs.add(m.group(1))
            by_id[m.group(2)] = m.group(1)
    return slugs, by_id


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    roots = sys.argv[1:]
    slugs, by_id = catalog()
    used = {}
    for root in roots:
      for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if not d.startswith(".")]
        top_vault = os.path.isdir(os.path.join(root, ".obsidian")) and os.path.samefile(dp, root)
        for f in fns:
            full = os.path.join(dp, f)
            if top_vault:
                continue  # 저장소 맨 위 낱개 파일은 읽지 않는다
            try:
                if getattr(os.stat(full), "st_flags", 0) & 0x40000000:  # SF_DATALESS: iCloud 가 안 받은 파일
                    continue
            except OSError:
                continue
            name = unicodedata.normalize("NFC", f)
            m = re.match(r"짤 ([a-z0-9-]+) ", name)
            if m and m.group(1) in slugs:
                used.setdefault(m.group(1), set()).add(os.path.relpath(full, root))
            if name.endswith(".md") and not name.endswith(".excalidraw.md"):
                try:
                    text = open(full, encoding="utf-8").read()
                except Exception:  # noqa: BLE001
                    continue
                for mid in re.findall(r"i\.imgflip\.com/([A-Za-z0-9]+)\.", text):
                    slug = by_id.get(mid, "imgflip-" + mid)
                    used.setdefault(slug, set()).add(os.path.relpath(full, root))
    if not used:
        print("아직 쓴 짤 없음")
    for slug in sorted(used):
        print(f"{slug:28} {len(used[slug])}곳  " + ", ".join(sorted(used[slug]))[:160])
    print(f"\n사전 {len(slugs)}개 중 {len([s for s in used if s in slugs])}개 사용함")
    return 0


if __name__ == "__main__":
    sys.exit(main())
