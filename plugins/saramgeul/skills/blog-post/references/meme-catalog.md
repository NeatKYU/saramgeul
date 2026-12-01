# 짤 사전 (imgflip 인기 100개, 2026-12 확인)

그림 100개를 하나씩 열어 보고 정리했다. 그림 파일은 이 저장소에 넣지 않는다(쓸 때마다 imgflip 에서 받는다).

- **slug**: 짤 파일 이름에 넣는 영문 이름. 저장할 때 `그림/짤 <slug> <설명>.jpg` 로 이름 지으면 `scripts/used_memes.py` 가 「이미 쓴 짤」로 찾아낸다.
- **종류**: 만화(애니·만화 캐릭터), 그림(손그림·일러스트), 사진(널리 쓰이는 밈 사진 — 영화·방송 장면, 스톡 사진). 정치인·뉴스 캡처와 민감한 소재는 맨 아래 「쓰지 않는 짤」로 뺐다.
- **글 놓는 곳**: `caption_meme.py --label "x%,y%,크기%,글"` 에 그대로 넣을 수 있는 대략의 좌표(x·크기는 너비, y 는 높이 기준). 대략이라 만든 뒤 반드시 열어 보고 옮긴다.

| slug | 원래 이름 | 종류 | 뜻 · 언제 쓰나 | 글 놓는 곳 (x%,y%,크기%) | 주소 | 크기 |
|---|---|---|---|---|---|---|
| `drake` | Drake Hotline Bling | 사진 | 위는 싫다, 아래는 좋다. 두 방법 중 하나를 고른 이유 | 오른쪽 흰 칸 위 75%,25%,4.2% · 아래 75%,75%,4.2% (--plain 검은 글씨) | https://i.imgflip.com/30b1gx.jpg | 1200×1200 |
| `two-buttons` | Two Buttons | 만화 | 두 선택지 사이에서 진땀. 둘 다 버리기 아까운 결정 | 왼 버튼 30%,13%,5% · 오른 버튼 62%,9%,5% · 땀 흘리는 사람 50%,93%,6% | https://i.imgflip.com/1g8my4.jpg | 600×908 |
| `distracted-boyfriend` | Distracted Boyfriend | 사진 | 하던 걸 두고 새 것에 한눈팖 (새 기술·새 방법에 끌림) | 다른 여자 22%,60%,4% · 남자 55%,40%,4% · 여자친구 80%,55%,4% | https://i.imgflip.com/1ur9b0.jpg | 1200×800 |
| `uno-draw-25` | UNO Draw 25 Cards | 사진 | 그거 하느니 벌칙을 받겠다. 하기 싫은 일을 끝까지 피함 | 카드 빈 곳 25%,30%,5% · 사람 75%,90%,6% | https://i.imgflip.com/3lmzyx.jpg | 500×494 |
| `always-has-been` | Always Has Been | 사진 | 「원래 그랬어?」 「처음부터 그랬어」. 알고 보니 처음부터 그 상태 | 앞 우주인 45%,30%,4% · 뒤 우주인 80%,15%,4% | https://i.imgflip.com/46e43q.png | 960×540 |
| `anakin-padme` | Anakin Padme 4 Panel | 사진 | 좋은 쪽으로 말해 주길 바랐는데 말이 없음 (불안한 기대) | 왼위 25%,45%,4% · 오른위 75%,45%,4% · 왼아래 25%,95%,4% · 오른아래 생략 | https://i.imgflip.com/5c7lwq.png | 768×768 |
| `left-exit-12` | Left Exit 12 Off Ramp | 사진 | 정석 길을 두고 엉뚱한 길로 급히 꺾음 | 직진 화살표 55%,17%,4% · 출구 화살표 80%,17%,4% · 차 40%,78%,5% | https://i.imgflip.com/22bdq6.jpg | 804×767 |
| `grus-plan` | Gru's Plan | 만화 | 계획 1·2 는 좋은데 3 에서 구멍이 보이고 4 에서 다시 보며 얼어붙음 | 판 38%,26%,2.2% · 88%,26%,2.2% · 38.5%,76%,2.2% · 88.5%,76%,2.2% (3·4 는 같은 글, --plain 검은 글씨, 판 하나에 한 줄 8자 정도) | https://i.imgflip.com/26jxvz.jpg | 700×449 |
| `epic-handshake` | Epic Handshake | 그림 | 서로 다른 둘이 한 가지에는 뜻이 맞음 | 왼팔 20%,60%,5% · 오른팔 80%,60%,5% · 맞잡은 손 50%,18%,5% | https://i.imgflip.com/28j0te.jpg | 900×645 |
| `disaster-girl` | Disaster Girl | 사진 | 불난 상황을 만든 장본인이 태연하게 웃음 (내가 낸 사고) | 불난 집 35%,25%,5% · 아이 75%,88%,5% | https://i.imgflip.com/23ls.jpg | 500×375 |
| `running-away-balloon` | Running Away Balloon | 만화 | 잡으려는 것을 다른 것이 막아서 놓침 | 위: 사람 25%,22%,4% · 풍선 85%,20%,4% / 아래: 분홍 20%,78%,4% · 사람 50%,72%,4% · 풍선 90%,72%,4% | https://i.imgflip.com/261o3j.jpg | 761×1024 |
| `marked-safe-from` | Marked Safe From | 그림 | 오늘 ○○ 에서 무사함 (피해 간 일) | 가운데 빈 줄 50%,52%,6% | https://i.imgflip.com/2odckz.jpg | 618×499 |
| `sad-pablo-escobar` | Sad Pablo Escobar | 사진 | 기다리다 지쳐 쓸쓸함 (답 없음, 할 일 없음) | 위 50%,25%,4% · 왼아래 25%,75%,4% · 오른아래 75%,75%,4% | https://i.imgflip.com/1c1uej.jpg | 720×709 |
| `waiting-skeleton` | Waiting Skeleton | 사진 | 한참 기다림 (응답·빌드·리뷰) | 위 50%,10%,7% · 아래 50%,90%,7% | https://i.imgflip.com/2fm6x.jpg | 298×403 |
| `x-x-everywhere` | X, X Everywhere | 만화 | 어딜 봐도 그것뿐 (같은 문제가 곳곳에) | 위 50%,8%,5% · 아래 50%,92%,5% | https://i.imgflip.com/1ihzfe.jpg | 2118×1440 |
| `trade-offer` | Trade Offer | 사진 | 나는 이걸 받고 너는 이걸 받는 거래 (손해 보는 맞바꿈) | i receive 25%,32%,4% · you receive 75%,32%,4% | https://i.imgflip.com/54hjww.jpg | 607×794 |
| `woman-yelling-at-cat` | Woman Yelling At Cat | 사진 | 한쪽은 화내며 따지고 한쪽은 태연함 | 여자 25%,10%,4% · 고양이 75%,10%,4% | https://i.imgflip.com/345v97.jpg | 680×438 |
| `batman-slapping-robin` | Batman Slapping Robin | 만화 | 말 끝나기 전에 바로 반박·제지 | 로빈 말풍선 30%,12%,4% · 배트맨 말풍선 75%,10%,4% | https://i.imgflip.com/9ehk.jpg | 400×387 |
| `one-does-not-simply` | One Does Not Simply | 사진 | 그게 그렇게 쉽게 되는 게 아니다 | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/1bij.jpg | 568×335 |
| `squidward-window` | Squidward window | 만화 | 나만 빠지고 밖에서 다들 신남 (소외) | 징징이 25%,60%,4% · 밖 둘 75%,45%,4% | https://i.imgflip.com/145qvv.jpg | 598×420 |
| `mocking-spongebob` | Mocking Spongebob | 만화 | 남의 말을 비꼬아 따라 함 | 위 50%,8%,6% · 아래 50%,92%,6% | https://i.imgflip.com/1otk96.jpg | 502×353 |
| `is-this-a-pigeon` | Is This A Pigeon | 만화 | 엉뚱한 것을 다른 것으로 착각 | 사람 21%,78%,8% · 나비 83%,41%,4.5% · 자막 50%,94%,5% | https://i.imgflip.com/1o00in.jpg | 1587×1425 |
| `ancient-aliens` | Ancient Aliens | 사진 | 설명 못 할 일은 다 그것 탓으로 돌림 | 아래 50%,88%,6% | https://i.imgflip.com/26am.jpg | 500×437 |
| `zero-days-without` | 0 days without (Lenny, Simpsons) | 만화 | 사고 없는 날 0일 (또 터짐, 버릇처럼 반복) | 간판 아래 빈 곳 65%,62%,5% | https://i.imgflip.com/72epa9.png | 619×403 |
| `absolute-cinema` | Absolute Cinema | 사진 | 감탄, 완벽하다 | 아래 50%,90%,6% | https://i.imgflip.com/8d317n.png | 936×725 |
| `expanding-brain` | Expanding Brain | 그림 | 갈수록 「똑똑해지는」 단계 (보통은 반어) | 왼쪽 칸 30%,12%,3% · 30%,37%,3% · 30%,62%,3% · 30%,87%,3% | https://i.imgflip.com/1jwhww.jpg | 857×1202 |
| `bike-fall` | Bike Fall | 만화 | 스스로 발등 찍기 (자초한 실패) | 1칸 사람 50%,22%,5% · 막대 40%,48%,4% · 3칸 50%,92%,5% | https://i.imgflip.com/1b42wl.jpg | 500×680 |
| `trophy-if-i-had-one` | This Is Where I'd Put My Trophy If I Had One | 만화 | 그런 걸 받아 본 적이 없다 (칭찬·성공 경험 없음) | 빈 받침 50%,20%,5% · 아래 50%,95%,5% | https://i.imgflip.com/1wz1x.jpg | 300×418 |
| `oprah-you-get-a` | Oprah You Get A | 사진 | 모두에게 나눠 줌 (모두에게 다 보냄) | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/gtj5t.jpg | 620×465 |
| `theyre-the-same-picture` | They're The Same Picture | 사진 | 둘이 사실 같은 것 | 왼 종이 25%,15%,3.5% · 오른 종이 70%,15%,3.5% | https://i.imgflip.com/2za3u1.jpg | 1363×1524 |
| `buff-doge-vs-cheems` | Buff Doge vs. Cheems | 만화 | 예전엔 강했는데 지금은 약함 (또는 그 반대) | 강한 개 20%,88%,4% · 약한 개 80%,88%,4% · 위 글 20%,8%,3.5% · 80%,8%,3.5% | https://i.imgflip.com/43a45p.png | 937×720 |
| `you-guys-are-getting-paid` | You Guys are Getting Paid | 사진 | 이걸 돈 받고 한다고? (부러움·어이없음) | 아래 50%,90%,5% | https://i.imgflip.com/2xscjb.png | 520×358 |
| `this-is-fine` | This Is Fine | 만화 | 불이 났는데 괜찮은 척 (문제를 모르는 채 태연) | 왼쪽 칸 위 25%,11%,4% · 개 19%,67%,4% · 오른쪽 아래 75%,93%,3.5% | https://i.imgflip.com/wxica.jpg | 580×282 |
| `tuxedo-pooh` | Tuxedo Winnie The Pooh | 만화 | 같은 걸 고상하게 부르면 (평범한 말 vs 거창한 말) | 오른쪽 위 70%,25%,4.5% · 아래 70%,75%,4.5% | https://i.imgflip.com/2ybua0.png | 800×582 |
| `megamind-peeking` | Megamind peeking | 만화 | 없어? (○○ 없어?) 빈정대며 묻기 | 위 50%,10%,6% | https://i.imgflip.com/64sz4u.png | 540×540 |
| `hide-the-pain-harold` | Hide the Pain Harold | 사진 | 웃고 있지만 속은 괴로움 | 위 50%,10%,5% · 아래 50%,92%,5% | https://i.imgflip.com/gk5el.jpg | 480×601 |
| `they-dont-know` | They don't know | 그림 | 나만 아는 사실을 혼자 품고 있음 | 구석 사람 위 25%,8%,4% · 파티 사람들 70%,30%,3.5% | https://i.imgflip.com/4pn1an.png | 671×673 |
| `pawn-stars-best-i-can-do` | Pawn Stars Best I Can Do | 사진 | 후려친 가격·조건 (그게 최선이라고?) | 아래 50%,90%,5% | https://i.imgflip.com/19vcz0.jpg | 624×352 |
| `roll-safe` | Roll Safe Think About It | 사진 | 잔꾀 (문제를 안 만들면 고칠 일도 없지) | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/1h7in3.jpg | 702×395 |
| `bell-curve` | Bell Curve | 그림 | 초보와 고수는 같은 답, 중간만 복잡하게 함 | 왼쪽 15%,55%,3.5% · 가운데 50%,12%,3.5% · 오른쪽 85%,55%,3.5% | https://i.imgflip.com/8tw3vb.png | 675×499 |
| `i-bet-hes-thinking` | I Bet He's Thinking About Other Women | 사진 | 한 사람은 의심, 다른 사람은 엉뚱한 생각 중 | 여자 25%,10%,4% · 남자 75%,10%,4% | https://i.imgflip.com/1tl71a.jpg | 1654×930 |
| `monkey-puppet` | Monkey Puppet | 만화 | 들켰다, 어색하게 눈 돌림 | 위 50%,8%,5% | https://i.imgflip.com/2gnnjh.jpg | 923×768 |
| `soldier-protecting-child` | Soldier protecting sleeping child | 만화 | 온몸으로 막아 주는 것 (지키는 장치) | 공격 15%,15%,4% · 군인 40%,55%,4% · 자는 아이 78%,85%,4% | https://i.imgflip.com/2tzo2k.jpg | 540×440 |
| `clown-applying-makeup` | Clown Applying Makeup | 사진 | 한 단계씩 스스로 광대가 됨 (점점 망하는 결정들) | 왼쪽 칸 30%,12%,3.5% · 30%,37%,3.5% · 30%,62%,3.5% · 30%,87%,3.5% | https://i.imgflip.com/38el31.jpg | 750×798 |
| `two-guys-on-a-bus` | Two guys on a bus | 만화 | 같은 버스에서 한쪽은 절망, 한쪽은 신남 (같은 상황, 다른 상태) | 왼쪽 사람 27%,11%,3.6% · 오른쪽 사람 75%,11%,3.6% · 아래 50%,95%,3.4% | https://i.imgflip.com/5v6gwj.jpg | 762×675 |
| `imagination-spongebob` | Imagination Spongebob | 만화 | 상상력 (그냥 하면 되지 않아?) | 위 50%,8%,6% · 아래 50%,92%,6% | https://i.imgflip.com/3i7p.jpg | 500×366 |
| `spider-man-triple` | Spider Man Triple | 만화 | 셋이 서로 범인이라고 가리킴 | 왼 20%,35%,4% · 가운데 55%,22%,4% · 오른 80%,40%,4% | https://i.imgflip.com/3eqjd8.jpg | 600×551 |
| `inhaling-seagull` | Inhaling Seagull | 사진 | 점점 숨을 모아 마지막에 터짐 (참다가 폭발) | 각 칸 50%,12%,6% · 50%,37%,6% · 50%,62%,6% · 50%,87%,6% | https://i.imgflip.com/1w7ygt.jpg | 1269×2825 |
| `bad-luck-brian` | Bad Luck Brian | 사진 | 운 나쁜 일 (하필 그때) | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/1bip.jpg | 475×562 |
| `domino-effect` | Domino Effect | 사진 | 작은 일 하나가 큰 일로 번짐 | 작은 도미노 78%,82%,3.5% · 큰 도미노 32%,15%,4% | https://i.imgflip.com/2oo7h0.jpg | 820×565 |
| `evil-kermit` | Evil Kermit | 만화 | 속삭이는 나쁜 마음 (해선 안 되는 지름길) | 커밋 30%,88%,4.5% · 검은 커밋 75%,88%,4.5% | https://i.imgflip.com/1e7ql7.jpg | 700×325 |
| `three-headed-dragon` | Three-headed Dragon | 그림 | 둘은 멀쩡한데 하나가 엉뚱함 | 왼 20%,12%,4% · 가운데 50%,8%,4% · 오른 82%,12%,4% | https://i.imgflip.com/33e92f.jpg | 680×544 |
| `sleeping-shaq` | Sleeping Shaq | 사진 | 이건 신경 안 씀 / 이건 벌떡 일어남 (아래 칸에 영어 비속어가 박혀 있어 흰 상자로 덮을 것) | 왼쪽 위 25%,25%,4% · 왼쪽 아래 25%,75%,4% | https://i.imgflip.com/1nck6k.jpg | 640×631 |
| `boardroom-meeting` | Boardroom Meeting Suggestion | 만화 | 좋은 제안을 한 사람만 창밖으로 던져짐 | 사장 말풍선 55%,8%,3% · 세 사람 말풍선 22%,42%,2.5% · 45%,40%,2.5% · 72%,42%,2.5% | https://i.imgflip.com/m78d.jpg | 500×649 |
| `flex-tape` | Flex Tape | 사진 | 새는 곳을 테이프로 임시 땜질 | 위(새는 것) 50%,22%,5% · 아래(테이프) 50%,78%,5% | https://i.imgflip.com/2reqtg.png | 510×572 |
| `no-yes` | No - Yes | 사진 | Drake 의 흰 칸 버전, 싫다/좋다 | 오른 칸 위 70%,25%,4.5% · 아래 70%,75%,4.5% | https://i.imgflip.com/24zoa8.jpg | 429×343 |
| `types-of-headaches` | Types of Headaches meme | 그림 | 두통의 종류: 마지막 머리 전체가 빨간 것이 내 문제 | 네 번째 머리 위 78%,48%,4% | https://i.imgflip.com/1yz6z4.jpg | 483×497 |
| `train-hitting-school-bus` | A train hitting a school bus | 사진 | 멈춘 것을 큰 것이 들이받음 (예고된 충돌) | 버스 60%,15%,4% · 기차 30%,45%,4% | https://i.imgflip.com/434i5j.png | 920×1086 |
| `where-monkey` | where monkey | 사진 | 어디 갔어? (사라진 것을 찾음) | 위 50%,10%,6% | https://i.imgflip.com/58eyvu.png | 1113×629 |
| `scooby-doo-mask-reveal` | Scooby doo mask reveal | 만화 | 가면을 벗기니 진짜 정체가 따로 있었다 (진짜 원인) | 1칸 가면 25%,45%,3.5% · 4칸 정체 25%,95%,3.5% · 프레드 70%,45%,3.5% | https://i.imgflip.com/2eeunw.jpg | 720×960 |
| `laughing-leo` | Laughing Leo | 사진 | 비웃음, 어이없어서 웃음 | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/4acd7j.png | 470×470 |
| `panik-kalm-panik` | Panik Kalm Panik | 그림 | 당황 → 안심 → 다시 당황 | 왼쪽 칸 25%,17%,4% · 25%,50%,4% · 25%,83%,4% | https://i.imgflip.com/3qqcim.png | 640×881 |
| `anime-girl-terminator` | Anime Girl Hiding from Terminator | 만화 | 무서운 것을 피해 숨음 | 터미네이터 20%,40%,4% · 아이 70%,85%,4% | https://i.imgflip.com/3po4m7.jpg | 581×633 |
| `futurama-fry` | Futurama Fry | 만화 | ○○ 인지 ○○ 인지 모르겠다 (의심) | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/1bgw.jpg | 552×414 |
| `aj-styles-undertaker` | AJ Styles & Undertaker | 사진 | 뒤에서 다가오는 진짜 문제 | 앞사람 35%,88%,4.5% · 뒷사람 70%,15%,4.5% | https://i.imgflip.com/3vfrmx.jpg | 933×525 |
| `whisper-and-goosebumps` | Whisper and Goosebumps | 사진 | 한 마디에 소름 (무서운 말) | 위(속삭임) 50%,15%,5% · 아래(소름) 50%,80%,5% | https://i.imgflip.com/1op9wy.jpg | 600×600 |
| `grant-gustin-over-grave` | Grant Gustin over grave | 사진 | 끝난 것(지운 기능·옛 방식) 앞에서 승리 포즈 | 무덤 25%,40%,4% · 사람 70%,75%,4% | https://i.imgflip.com/3nx72a.png | 500×475 |
| `spider-man-pointing` | spiderman pointing at spiderman | 만화 | 둘이 서로를 가리킴, 똑같은 둘 (같은 것이 두 개) | 왼 24%,86%,4.2% · 오른 77%,86%,4.2% · 위 50%,9%,4.6% | https://i.imgflip.com/1tkjq9.jpg | 800×450 |
| `grim-reaper-knocking` | Grim Reaper Knocking Door | 만화 | 하나씩 차례로 무너짐, 다음은 너 | 문 세 개 20%,12%,3.5% · 45%,12%,3.5% · 85%,12%,3.5% · 저승사자 60%,85%,4% | https://i.imgflip.com/1qg8fp.jpg | 500×312 |
| `surprised-pikachu` | Surprised Pikachu | 만화 | 뻔한 결과에 놀람 (내가 만든 원인) | --box 0,0,100%,40% 의 흰 칸에 줄 단위 글 | https://i.imgflip.com/2kbn1e.jpg | 1893×1893 |
| `scientist-myself` | You know, I'm something of a scientist myself | 사진 | 나도 그 분야 좀 안다 (잘난 척) | 위 50%,10%,5% · 아래 50%,90%,5% | https://i.imgflip.com/27qxmb.jpg | 1200×600 |
| `grandma-finds-internet` | Grandma Finds The Internet | 사진 | 처음 보는 것에 놀람 (낯선 도구) | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/1bhw.jpg | 640×480 |
| `say-the-line-bart` | say the line bart! simpsons | 만화 | 다들 그 말을 기다림, 마지못해 그 말을 함 | 위 군중 50%,15%,4% · 바트 50%,55%,4% · 아래 50%,92%,4% | https://i.imgflip.com/176h0h.jpg | 395×650 |
| `charlie-conspiracy` | Charlie Conspiracy (Always Sunny in Philidelphia) | 사진 | 혼자 음모론처럼 원인을 엮음 | 위 50%,10%,5% · 아래 50%,90%,5% | https://i.imgflip.com/1itoun.jpg | 1024×768 |
| `blank-nut-button` | Blank Nut Button | 사진 | 참지 못하고 누름 | 버튼 30%,62%,6% | https://i.imgflip.com/1yxkcp.jpg | 600×446 |
| `we-are-not-the-same` | Gus Fring we are not the same | 사진 | 너는 ○○, 나는 ○○, 우리는 달라 | 위 50%,8%,4% · 가운데 50%,50%,4% · 아래 50%,92%,4% | https://i.imgflip.com/5o32tt.png | 700×1000 |
| `drake-blank` | Drake Blank | 사진 | Drake 의 흰 칸 버전 (가로가 더 넓음) | 오른 칸 위 75%,25%,4.5% · 아래 75%,75%,4.5% | https://i.imgflip.com/1iruch.jpg | 717×717 |
| `cmon-do-something` | c'mon do something | 그림 | 뭐라도 해 봐 (막대로 쿡쿡) | 오른쪽 흰 곳 70%,45%,5% | https://i.imgflip.com/bwu6w.jpg | 448×519 |
| `is-this-butterfly` | is this butterfly | 만화 | is-this-a-pigeon 과 같은 그림 (다른 해상도) | is-this-a-pigeon 과 같음 | https://i.imgflip.com/2cjr7j.jpg | 1587×1425 |
| `two-paths` | Two Paths | 만화 | 밝은 길과 어두운 길 중 선택 | 왼 성 25%,12%,4% · 오른 성 75%,12%,4% · 아이 55%,85%,4% | https://i.imgflip.com/54d9lj.png | 416×416 |
| `leonardo-cheers` | Leonardo Dicaprio Cheers | 사진 | 건배, 잘했다 (축하) | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/39t1o.jpg | 600×400 |
| `scroll-of-truth` | The Scroll Of Truth | 만화 | 진실이 적힌 두루마리를 보고 던져 버림 (듣기 싫은 진실) | 두루마리 32%,72%,3.5% | https://i.imgflip.com/21tqf4.jpg | 1280×1236 |
| `look-at-me` | Look At Me | 사진 | 이제 내가 대장이다 (주도권을 가져감) | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/hmt3v.jpg | 300×300 |
| `yoda` | Star Wars Yoda | 사진 | 지혜로운 한 마디 | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/8k0sa.jpg | 620×714 |
| `im-the-captain-now` | I'm The Captain Now | 사진 | look-at-me 의 다른 장면 | 위 50%,10%,6% · 아래 50%,90%,6% | https://i.imgflip.com/hlmst.jpg | 478×350 |
| `the-rock-driving` | The Rock Driving | 사진 | 옆 사람 말에 기겁 (뜻밖의 말) | 말풍선 1 75%,15%,4% · 말풍선 2 75%,47%,4% | https://i.imgflip.com/grr.jpg | 568×700 |
| `competition-squidward` | whe i'm in a competition and my opponent is | 만화 | 상대가 너무 강함 (위에 영어 글이 박혀 있어 흰 상자로 덮을 것) | 위 흰 칸 --box 0,0,100%,55% | https://i.imgflip.com/5youx3.jpg | 916×900 |

## 쓰지 않는 짤

Bernie I Am Once Again Asking For Your Support(정치인), Bernie Sanders Once Again Asking(정치인), Change My Mind(정치 논객 사진), Y'all Got Any More Of That(마약 소재), George Bush 9/11(정치·뉴스 사진), Mother Ignoring Kid Drowning In A Pool(물에 빠진 아이), Friendship ended(일반인 사진(실명 글)), All My Homies Hate(일반인 단체 사진·혐오 소재), Megamind no bitches(욕설 소재(같은 그림은 megamind-peeking 으로)), Who Killed Hannibal(총기 소재), A second plane has just hit(정치·뉴스 사진), Bugs bunny communist(정치 상징), Trump Bill Signing(정치인)

## 고르는 요령

1. 그 문단에서 일어난 일을 한 줄로 적는다(예: 「똑같아 보이는 둘이 사실 다른 폰이었다」).
2. 표의 「뜻」 칸에서 그 한 줄과 맞는 짤을 찾는다. 뜻이 맞는 짤이 여럿이면 `used_memes.py` 로 저장소에서 안 쓴 짤을 고른다.
3. 짤에 붙일 글을 정한다. 이름표가 있어야 뜻이 통하는 짤이 대부분이다. 그림만 보고 상황이 읽히는지 마지막에 확인한다.
