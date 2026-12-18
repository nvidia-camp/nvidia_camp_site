# Kaggle · Hugging Face 가이드 · 로컬 DESIGN.md

공통 디자인 기준: [site/DESIGN.md](../../../DESIGN.md)

## 페이지 구성

- 상단 4탭 구조 (`site.toml [setup_pages] "datasets"`):
  1. `index.html` · **공통 흐름**: 4단계 모션 그래픽(`Kaggle` ZIP 묶음 / `Hugging Face` split 파일 선택 전환, 단계 버튼 1~4, 자동 재생), 두 플랫폼 비교표, 다운로드 전 확인 4가지, 대표 사례 이동 카드, 코드 한 줄 요약
  2. `kaggle/index.html` · **Kaggle**: 대표 사례 `Netflix Movies and TV Shows` (`shivamb/netflix-shows`) 웹 화면 캡처 5단계 + 하단 `kagglehub` 한 줄 참고
  3. `huggingface/index.html` · **Hugging Face**: 대표 사례 `stanfordnlp/imdb` 웹 화면 캡처 4단계 + 하단 `datasets` 한 줄 참고
  4. `license/index.html` · **License**: 미니 3카드(CC 약자 4개, 자주 보이는 6가지 비교표, 두 사례 비교와 README 출처 표기 예시)

## 색상·토큰

- 공통 PDF 팔레트 재사용 (`#142849`, `#1C2B40`, `#222F44`, `#52667E`, `#F9FBFE`, `#FFFFFF`, `#F0F6FD`, `#D8E4F2`, `#1B2435`, 포인트 `#2F66DE`).
- 다크 모드(`@media (prefers-color-scheme: dark)` + `:root[data-theme="dark"]`)는 `setup/git`, `setup/ai-coding`과 같은 다크 팔레트(`#0E1626`, `#152038`, `#1A2844`, `#2A3B5C`, `#A9C3EC`, `#7FA6FF`)를 사용.

## 캡처·모션 그래픽 규칙

- 4단계 모션 그래픽(`#sc-flow`)은 `setup/git`의 `tokenOps` 패턴을 따라 외부 라이브러리 없이 순수 HTML/CSS/JS로 구현, 모바일(`<=760px`) 세로 스택 및 `prefers-reduced-motion: reduce` 대응.
- 2026-12-18 ego lite(`Profile 1`)로 실제 웹 화면 캡처 (`_work/shots/`).
- 개인 프로필 아이콘·계정 영역은 상단 전역 바 크롭(Kaggle) 또는 배경색 마스킹(Hugging Face)으로 제거.
- 주석(강조 테두리 `#2F66DE` + 번호 배지 `#142849`)은 `_work/process_shots.py`로 입혀 256색 최적화 PNG로 저장하고, `_work/build_pages.py`가 `data:image/png;base64,...`로 각 HTML에 인라인 포함.
- 모든 캡처 이미지는 클릭 및 키보드(`Enter`/`Space`)로 `<dialog class="zoom">` 확대 보기 지원.
