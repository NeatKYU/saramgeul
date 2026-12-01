"""글 속 그림·링크가 실제로 열리는지 확인한다 (옵시디언 `![[…]]`·`[[…]]`, 마크다운 `![](…)`).

    python3 check_links.py <글.md> [--remote]

- 옵시디언 저장소(.obsidian 폴더가 있는 위)를 찾아, 링크가 가리키는 파일이 있는지 본다.
  `![[그림/이름.excalidraw]]` 는 `그림/이름.excalidraw.md` 로 풀린다.
- 파일 이름이 macOS 한계(NFD 255바이트)에 가까운지 본다 — 한글은 자모로 풀려 금방 넘고, 넘으면 조용히 잘린다.
- --remote 를 주면 http 그림 주소가 실제 그림인지 헤더만 받아 확인한다(내려받지 않음).
"""
import os
import re
import sys
import unicodedata
import urllib.request

NFC = lambda s: unicodedata.normalize("NFC", s)


def vault_root(path):
    d = os.path.dirname(os.path.abspath(path))
    while d != "/":
        if os.path.isdir(os.path.join(d, ".obsidian")):
            return d
        d = os.path.dirname(d)
    return os.path.dirname(os.path.abspath(path))


def all_files(root):
    out = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [x for x in dns if not x.startswith(".")]
        for f in fns:
            out.append(NFC(os.path.relpath(os.path.join(dp, f), root)))
    return out


def resolve(target, files):
    t = NFC(target.split("|")[0].split("#")[0].strip())
    cands = [t, t + ".md"]
    for c in cands:
        hits = [f for f in files if f == c or f.endswith("/" + c)]
        if hits:
            return hits
    return []


def head_ok(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, r.headers.get("content-type", "")
    except Exception as e:  # noqa: BLE001
        return None, str(e)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    note = sys.argv[1]
    remote = "--remote" in sys.argv
    md = open(note, encoding="utf-8").read()
    root = vault_root(note)
    files = all_files(root)
    problems = 0

    nb = len(unicodedata.normalize("NFD", os.path.basename(note)).encode())
    print(f"글 파일 이름 {nb}바이트 (한계 255)" + ("  ⚠ 너무 김" if nb > 240 else ""))
    problems += nb > 240

    wiki = re.findall(r"(!?)\[\[([^\]]+)\]\]", md)
    for bang, target in wiki:
        hits = resolve(target, files)
        kind = "끼움" if bang else "링크"
        if not hits:
            problems += 1
            print(f"⚠ {kind} 못 찾음: [[{target}]]")
        elif len(hits) > 1:
            print(f"  {kind} 여러 개와 맞음(가장 가까운 것이 쓰임): [[{target}]] → {hits}")
        else:
            fb = len(unicodedata.normalize("NFD", os.path.basename(hits[0])).encode())
            flag = "  ⚠ 파일 이름이 너무 김" if fb > 240 else ""
            problems += fb > 240
            print(f"ok {kind}: [[{target}]] → {hits[0]}{flag}")

    for alt, url in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", md):
        if url.startswith("http"):
            if remote:
                status, ctype = head_ok(url)
                good = status == 200 and ctype.startswith("image/")
                problems += not good
                print(f"{'ok' if good else '⚠'} 원격 그림: {url} ({status} {ctype})")
            else:
                print(f"  원격 그림(확인 안 함, --remote): {url}")
        else:
            p = os.path.normpath(os.path.join(os.path.dirname(note), url))
            ok = os.path.exists(p)
            problems += not ok
            print(f"{'ok' if ok else '⚠ 없음'} 그림: {url}")

    print("\n결과:", "모두 열림" if problems == 0 else f"문제 {problems}개")
    return 0


if __name__ == "__main__":
    sys.exit(main())
