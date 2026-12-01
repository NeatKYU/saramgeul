# 사람글 (saramgeul)

개발하면서 겪은 문제·개선·장애를 사람이 쓴 블로그 글(velog 같은 한국어 개발 블로그)처럼 정리하는 스킬 `blog-post` 를 담은 플러그인이다.

- 문제 → 원인(처음에 틀린 생각까지) → 해결을 이어지는 문단으로 쓰고, 막힌 일은 그 자리에 녹인다.
- 헷갈리는 곳에 Excalidraw 설명 그림을 코드로 만들어 넣는다(`scripts/excalidraw_lib.py`, 미리보기 `scripts/preview.py`).
- 인터넷 짤(imgflip, 실제 인물 없는 것)을 넣고, 빈 칸 템플릿이면 상황을 적어 넣는다(`scripts/caption_meme.py`).
- velog 글 644편 실측 기준으로 AI 티(소제목 남발, 굵게, 긴 줄표, 이모지, 요약 상자, 짧게 끊는 문장)를 숫자로 검사한다(`scripts/check_style.py`).
- 그림·짤 링크와 한글 파일 이름 길이를 확인한다(`scripts/check_links.py`).

설치(Claude Code):

```
/plugin marketplace add NeatKYU/saramgeul
/plugin install saramgeul@saramgeul
```

쓰는 법: "이번 작업 블로그 글처럼 옵시디언에 정리해줘", "이 장애 트러블슈팅 글로 써줘".

필요한 것: python3, 그림 미리보기·짤 글 넣기에 Google Chrome(헤드리스), 옵시디언 Excalidraw 플러그인.
