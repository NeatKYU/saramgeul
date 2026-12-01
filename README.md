# 사람글 (saramgeul)

개발하면서 겪은 일을 **사람이 쓴 블로그 글처럼** 정리해 주는 Claude Code 플러그인이다.

AI 에게 "블로그 글처럼 써줘"라고 하면 보통 소제목이 스무 개 넘고, 굵은 글씨와 이모지, 요약 상자, 짧게 툭툭 끊는 문장이 가득한 글이 나온다. 읽는 사람은 바로 "AI 가 썼네" 하고 알아챈다. 사람글은 velog 한국어 개발 글 644편을 받아 사람이 실제로 어떻게 쓰는지 재고, 그 기준대로 쓰고 검사한다.

## 하는 일

- **이어지는 글**: 문제 → 원인(처음에 틀린 생각까지) → 해결을 문단으로 잇고, 막힌 일은 따로 떼지 않고 그 자리에 녹인다. 해라체, 소제목 6~8개.
- **설명 그림**: 헷갈리는 구조·시간 흐름을 Excalidraw 그림으로 코드로 만들고, 미리보기 PNG 로 직접 확인한 뒤 넣는다(옵시디언 Excalidraw 플러그인용 `.excalidraw.md`).
- **짤**: imgflip 의 인기 짤 중 실제 인물이 없는 것을 골라 넣는다. 빈 칸 템플릿이나 이름표 짤이면 상황에 맞는 글을 얹는다.
- **AI 티 검사**: 소제목 수, 굵게, 긴 줄표, 이모지, 인용 상자, 문장·문단 길이, "셈이다" 같은 버릇 표현을 사람 글 기준값과 비교한다.
- **링크 검사**: 그림·짤 링크가 실제로 열리는지, 한글 파일 이름이 macOS 한계(255바이트)에 걸려 잘리지 않는지 본다.

| | 사람 글 (velog, 2022년까지 중앙값) | 흔한 AI 글 |
|---|---|---|
| 소제목 수 | 8 | 20~30 |
| 굵게 (1천 자당) | 0.9 | 10 이상 |
| 긴 줄표 「—」 | 0 | 1~2 |
| 문장 평균 길이 | 51자 | 30자대 |

## 설치

Claude Code 에서:

```
/plugin marketplace add NeatKYU/saramgeul
/plugin install saramgeul@saramgeul
```

## 쓰는 법

아무 프로젝트에서나 이렇게 말하면 된다.

- "이번 성능 개선한 거 블로그 글처럼 옵시디언에 정리해줘"
- "어제 장애 트러블슈팅 글로 써줘, 그림이랑 짤도 넣어서"

저장할 곳(옵시디언 저장소·폴더 또는 그냥 파일)을 물어본 뒤 쓰고, 다 쓰면 검사 결과와 함께 알려 준다. 스크립트만 따로 써도 된다.

```bash
python3 plugins/saramgeul/skills/blog-post/scripts/check_style.py 내글.md
```

## 필요한 것

- python3
- 그림 미리보기·짤 글 넣기: Google Chrome (헤드리스로 PNG 를 찍는다), macOS 면 `sips`
- 옵시디언에 그림을 넣으려면 Excalidraw 플러그인. 읽기 모드에서 그림 대신 「Switch to EXCALIDRAW VIEW」가 보이면 Excalidraw 설정 「Render as image when in markdown reading mode of an Excalidraw file」을 켠다.

## 라이선스

MIT
