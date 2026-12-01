# 옵시디언에 저장할 때

## 위치와 이름

- 저장 위치는 사용자에게 묻는다(저장소 경로, 폴더). 한 번 정해 주면 그 대화에서는 같은 곳에 둔다.
- 노트 이름은 「<무슨 일이 있었나 한 줄> (<핵심 원인이나 결과>).md」처럼 쓰되 **짧게**. macOS 는 한글 파일 이름을 자모로 풀어(NFD) 세는데 255바이트를 넘으면 **경고 없이 잘린다**. 한글 40자 남짓이면 넘는다. 저장한 뒤 `ls` 로 이름이 온전한지 본다(`check_links.py` 가 바이트 수를 알려 준다).
- 그림·짤은 노트 옆 `그림/` 폴더.
- 저장소 루트에 비밀번호·토큰 노트가 있을 수 있으니 목록만 보고 열지 않는다.

## 문법

- 그림 끼우기: `![[그림/이름.excalidraw]]`, 일반 그림 `![[그림/짤.jpg|380]]`, 원격 그림 `![이름|420](https://…)`
- 부록은 접는 콜아웃: 줄마다 `> ` 를 붙이고, 코드 블록도 그 안에 `> ` 로 넣는다.
  ```
  > [!example]- 배포 기록과 코드 위치
  > - 커밋 「…」
  > ```
  > 원자료
  > ```
  ```
  `<details>` 는 옵시디언에서 안 먹는다.
- 첫 줄에 태그(`#프로젝트 #주제`), 둘째 줄에 날짜와 상태 한 줄을 두면 나중에 찾기 쉽다.

## 읽기 모드에서 Excalidraw 그림 대신 「⚠ Switch to EXCALIDRAW VIEW」가 보이면

그림 파일 탓이 아니다. Excalidraw 플러그인(2.25 무렵)은 읽기 모드로 **처음 열 때** 그림 바꾸기를 건너뛰는 경우가 있고, 예비 경로는 설정 「Render as image when in markdown reading mode of an Excalidraw file」(`renderImageInMarkdownReadingMode`, 기본 꺼짐)에 막힌다. 이 설정을 켜면 해결된다. 설정 변경이니 사용자에게 먼저 묻는다. 편집 모드에서는 원래 잘 보인다.

## 옵시디언 CLI 로 확인하기 (1.12 이상, 설정 › 일반 › 고급에서 켬)

```bash
OBS=/Applications/Obsidian.app/Contents/MacOS/obsidian-cli   # 맥 기준
$OBS eval code='(async()=>{ /* app.* 사용 */ return "결과" })()'
$OBS dev:screenshot path=/tmp/obs.png      # 화면 캡처 → Read 로 확인
$OBS dev:debug on; $OBS dev:console level=error   # 콘솔 오류
```

- Excalidraw 그림이 실제로 그려지는지: `app.plugins.plugins["obsidian-excalidraw-plugin"].ea.createSVG("<경로>.excalidraw.md", true)` 가 SVG 를 돌려주면 그림 파일은 정상이다.
- 창이 다른 창 뒤에 가려져 있으면(`document.visibilityState === "hidden"`) 읽기 화면이 그려지지 않아 빈 화면·예전 캡처가 나온다. 고장으로 오해하지 않는다.
- 탭을 다시 만들거나 모드를 바꾸는 시험은 사용자 화면을 바꾸므로 최소로 하고, 끝나면 원래대로 돌린다.
