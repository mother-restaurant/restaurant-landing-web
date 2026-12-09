# restaurant-landing-web

엄마식당 소개 페이지 + 매장 기기(태블릿·배터리) 추천. 정적 HTML/CSS 만, JS·외부 폰트·추적 없음.

- 수정: `public/index.html`, `public/style.css`
- 로컬 확인: `public/index.html` 을 브라우저로 열기
- Docker: `docker build -t restaurant-landing-web . && docker run -p 5176:80 restaurant-landing-web`
- 제품 가격은 페이지에 적힌 확인 날짜 기준. 바뀌면 표와 날짜를 같이 고친다.
- 상표 로고·제품 이미지는 넣지 않는다 (제품명은 텍스트로만).

## 소개 영상 (public/intro.mp4)

코드로 그린 모션그래픽이다. 고치려면 `video/scene.html` 의 글·시간을 바꾸고 다시 뽑는다
(필요: Chrome, Python `websocket-client`, ffmpeg, 글꼴 Pretendard 설치):

```
python3 video/frames.py file://$PWD/video/scene.html /tmp/frames 30 44.5
ffmpeg -framerate 30 -i /tmp/frames/f%05d.png -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -movflags +faststart -an public/intro.mp4
ffmpeg -i /tmp/frames/f01200.png -q:v 4 public/intro-poster.jpg
```

## 브랜드

표기: **songkim’s 엄마식당** (브랜드 songkim, 제품 엄마식당). 색: 코랄 `#f2703f` · 밤색 `#4a2418` · 크림 `#fff8ee`.

- `public/logo-songkims.png` 가로 로고 (크림 배경, 헤더·푸터)
- `public/mark-32.png` · `mark-180.png` · `mark-512.png` 그릇 심볼 (파비콘·홈 화면 아이콘·영상)
- `public/og-songkims.jpg` 공유 미리보기, `public/poster-songkims.jpg` 목표 섹션 그림
- 도메인이 정해지면 `index.html` 의 `og:image` 를 전체 주소(https://…)로 바꾼다.

## 다국어 (15개 언어)

- 한국어가 기본(`public/index.html`), 나머지는 `public/<코드>/index.html` 정적 페이지입니다. JS 없이 상단 지구본 메뉴로 언어를 바꿉니다.
- 코드: en zh es hi ar fr pt ru id bn ur de ja vi. 아랍어(ar)·우르두어(ur)는 오른쪽→왼쪽(RTL)으로 표시됩니다.
- 문구를 고치려면 `i18n/<코드>.json` 을 수정하고 다시 생성합니다. HTML 구조는 `i18n/template.html`, 한국어 기기 추천 블록은 `i18n/devices-ko.html` 입니다.

```bash
python3 i18n/build.py          # 15개 전부 생성
python3 i18n/build.py en ja    # 일부만
```

- 키가 빠졌거나 언어별 키가 다르면 생성이 멈춥니다.
- 가격의 "0" 은 언어별 통화로 표시합니다(원, $, ¥, €, ₹, ৳, R$, ₽, ₫, Rp, Rs, 円). 한국어 페이지만 다나와 가격과 확인 날짜를 보여줍니다.
- 번역은 기계 번역 수준이므로 공개 전에 원어민 검토를 권장합니다(특히 hi, bn, ar, ur).
