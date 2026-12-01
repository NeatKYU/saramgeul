"""블로그 글이 "AI 가 쓴 티"가 나는지 숫자로 잰다.

    python3 check_style.py <글.md>

기준값은 velog 한국어 기술 글 중 ChatGPT 이전(2022년까지) 글 145~173편의 중앙값이다(2026-12 실측).
부록(접는 콜아웃 `> [!…]-` 이나 `## 부록` 뒤)은 빼고 본문만 잰다.
판정이 ⚠ 인 줄을 먼저 고친다 — 숫자를 맞추려고 억지로 늘리지 말고, 쪼갠 문단을 잇고 꾸밈을 빼는 쪽으로.
"""
import re
import statistics as st
import sys

# (지표, 사람 글 중앙값, 경고 조건 설명, 경고 함수)
BASELINE = {
    "headings": 8,          # 글 하나의 # ~ ### 소제목 수
    "bold_per1k": 0.9,      # 1천 자당 **굵게**
    "emdash_per1k": 0.0,    # 1천 자당 긴 줄표 —
    "emoji_per1k": 0.0,     # 1천 자당 이모지 (그림·짤 링크 제외)
    "quote_per1k": 0.4,     # 1천 자당 인용·콜아웃 줄 (>)
    "bullet_ratio": 0.11,   # 목록 줄 / 전체 줄
    "sent_len": 51.0,       # 문장 평균 글자 수
    "para_len": 110.0,      # 서술 문단 평균 글자 수
    "excl_per1k": 1.2,      # 1천 자당 느낌표
}

AI_PHRASES = [
    "셈이다", "셈이었다", "범인은", "TL;DR", "두둥", "결론적으로", "시사하는 바", "살펴보겠습니다", "알아보겠습니다",
    "한 줄 요약", "핵심은", "정리하자면", "중요한 점은", "주목할 점은", "다음과 같다", "다음과 같습니다",
    "등골이", "드디어", "놀랍게도", "흥미롭게도", "결국 답은",
]

EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅❌]")


def body_of(md):
    lines = md.split("\n")
    out = []
    for ln in lines:
        if re.match(r"^>\s*\[![^\]]+\]-", ln) or re.match(r"^#{1,3}\s*부록", ln):
            break
        out.append(ln)
    return "\n".join(out)


def strip(md):
    md = re.sub(r"^---\n.*?\n---\n", "", md, flags=re.S)           # frontmatter
    md = re.sub(r"```.*?```", "\n", md, flags=re.S)                  # 코드 블록
    md = re.sub(r"!\[\[[^\]]*\]\]|!\[[^\]]*\]\([^)]*\)", "", md)      # 그림·짤
    md = re.sub(r"`[^`\n]*`", "CODE", md)
    md = re.sub(r"^#[^\s#].*$", "", md, flags=re.M)                  # 맨 위 태그 줄(#tag)
    return md


def sentences(text):
    s = re.split(r"(?<=[.!?…])\s+|(?<=[다요음함됨임])\s+(?=[가-힣A-Z])", text)
    return [x.strip() for x in s if len(x.strip()) > 3]


def prose_paragraphs(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    prose = []
    for p in paras:
        ls = [l for l in p.split("\n") if l.strip()]
        if all(re.match(r"\s*([#>|\-*+]|\d+\.|<|---)", l) for l in ls):
            continue
        prose.append(" ".join(l.strip() for l in ls if not re.match(r"\s*([#|]|<)", l)))
    return prose


def measure(md):
    body = body_of(md)
    t = strip(body)
    n = max(len(re.sub(r"\s", "", t)), 1)
    lines = [l for l in t.split("\n") if l.strip()]
    prose = prose_paragraphs(t)
    sents = [s for p in prose for s in sentences(p)]
    return {
        "headings": len(re.findall(r"^#{1,3}\s", t, re.M)),
        "bold_per1k": len(re.findall(r"\*\*[^*]+\*\*", t)) / n * 1000,
        "emdash_per1k": t.count("—") / n * 1000,
        "emoji_per1k": len(EMOJI.findall(t)) / n * 1000,
        "quote_per1k": len(re.findall(r"^>", t, re.M)) / n * 1000,
        "bullet_ratio": len(re.findall(r"^\s*([-*+]|\d+\.)\s", t, re.M)) / max(len(lines), 1),
        "sent_len": st.mean([len(s) for s in sents]) if sents else 0,
        "para_len": st.mean([len(p) for p in prose]) if prose else 0,
        "excl_per1k": t.count("!") / n * 1000,
        "_chars": n,
        "_heading_emoji": [h for h in re.findall(r"^#{1,3}\s.*$", t, re.M) if EMOJI.search(h)],
        "_phrases": {p: t.count(p) for p in AI_PHRASES if p in t},
        "_contrast": len(re.findall(r"(?:이|가) 아니라", t)),
    }


def verdict(k, v):
    b = BASELINE[k]
    if k == "headings":
        return v > 10
    if k in ("emdash_per1k", "emoji_per1k"):
        return v > 0.2
    if k == "bold_per1k":
        return v > 2.5
    if k == "quote_per1k":
        return v > 1.5
    if k == "bullet_ratio":
        return v > 0.2
    if k == "sent_len":
        return v < 40
    if k == "para_len":
        return v < 90
    if k == "excl_per1k":
        return v > 3
    return False


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    md = open(sys.argv[1], encoding="utf-8").read()
    m = measure(md)
    names = {
        "headings": "소제목 수", "bold_per1k": "굵게 /1천자", "emdash_per1k": "긴 줄표 /1천자",
        "emoji_per1k": "이모지 /1천자", "quote_per1k": "인용·상자 줄 /1천자", "bullet_ratio": "목록 줄 비율",
        "sent_len": "문장 평균 길이", "para_len": "문단 평균 길이", "excl_per1k": "느낌표 /1천자",
    }
    print(f"본문 {m['_chars']:,}자 (사람 글 중앙값 약 3,700~4,600자)\n")
    print(f"{'지표':16}{'사람 글':>10}{'이 글':>10}  판정")
    warn = 0
    for k, label in names.items():
        bad = verdict(k, m[k])
        warn += bad
        print(f"{label:16}{BASELINE[k]:>10.2f}{m[k]:>10.2f}  {'⚠' if bad else 'ok'}")
    if m["_heading_emoji"]:
        warn += 1
        print("\n⚠ 소제목에 이모지:", *m["_heading_emoji"], sep="\n  ")
    if m["_phrases"]:
        warn += 1
        print("\n⚠ AI 티 나는 표현:", ", ".join(f"{p}×{c}" for p, c in m["_phrases"].items()))
    if m["_contrast"] > 3:
        warn += 1
        print(f"\n⚠ 「~가 아니라 ~」 대비 문장 {m['_contrast']}번 — 3번 넘으면 버릇처럼 보인다")
    print("\n결과:", "통과" if warn == 0 else f"고칠 것 {warn}가지")
    return 0


if __name__ == "__main__":
    sys.exit(main())
