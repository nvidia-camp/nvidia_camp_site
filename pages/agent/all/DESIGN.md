# Agent 20일 종합 · Data Engineering 4일 종합

공통 기준: [사이트 DESIGN.md](../../../DESIGN.md). 색 토큰은 setup/docker와 같고, 날짜 색은 --d1~--d4(12/18·12/21·12/22·12/23).

## 구성 (2026-12-22, 공개 전)

- 사용자 요청: 12/23 팀 회고에서 학생들이 이야기 거리를 찾도록 4일을 한눈에. 글이 아닌 모션 그래픽으로 ① 사용한 데이터 이해 ② 어떻게 가공해 어떤 결과물을 만들었나 ③ 데이터 종류별 특징. 회고 질문은 넣지 않는다.
- 위치: `pages/agent/all/`(허브, 사이트 `/agent/`) + `pages/agent/all/data/`(4일 종합, `/agent/data/`). `site.toml [subject_all.agent]`에 하위 페이지와 `public = false`. 공개는 `public = true`로 바꾸고 배포.
- 허브: 20일 띠, 묶음 카드(01 Data Engineering) + "4일 종합 보기" 버튼 하나. 날짜별 페이지 링크는 두지 않는다.

## 4일 종합 = 파이프라인 한 장 (2026-12-23 다시 만듦)

- 첫 판(탭 3개: 데이터 이해 · 가공 흐름 단계 넘기기 · 결과물 파일 표)은 사용자 피드백으로 폐기: 한눈에 안 보임, 파이프라인으로 흐르지 않음, 결과물 표는 최악, '다시 보기' 대신 반복 + 재생/정지 한 버튼.
- 지금 판: SVG 한 장. 가로축 = 날짜 띠(원천 · 12/18 · 12/21 · 12/22 · 12/23 · 다음 수업), 관 3줄(정형 Dry Bean 표 · 비정형 PDF·HTML 문서 · 사진).
- 조각이 관을 따라 흐르며 스테이션에서 모양이 바뀐다: 표 → 중복 행 빨강 + 이상치 점 튀어나감 + 열 추가, 문서 → Chunk(겹침) → 벡터 막대, 사진 → 검수 체크. 두 줄이 DB 통으로 들어가고 사본은 DNN, 질문(?) → Top-K 막대는 Agent로.
- 스테이션 이름은 상자 위에 짧게(띠 이름과 겹치지 않게), 상자 아래에는 조각이 지날 때 꼬리표 3개(원본 보존 · 실행 기록 · 검토 대기)가 떨어진다 = 결과물 표 대신.
- 숫자는 출구 꼬리표만(13,611 → 13,543행, Chunk 427). 16초 한 바퀴 반복, 재생/정지 한 버튼. 동작 줄이기 설정이면 멈춘 장면으로 시작.
- 휴대폰(44rem 이하)은 같은 좌표를 세로로 돌려 위→아래로 흐른다(P() 함수만 다름). 세로에서는 띠에 날짜만.

## 값의 출처

- `make_facts.py`가 nvidia_camp 원천(07_agent/20261218/semester_02_datasets, 20261223/previous_results)에서 실제 값을 뽑아 `facts.json`에 저장 → `build.py`가 template.html에 넣어 index.html을 만든다. 숫자를 손으로 옮겨 적지 않는다.
- build.py는 페이지에 쓰는 값만 넣는다(행 수 · 중복 수 · Chunk 수 · 문서 수 · 작은 고양이 사진). facts.json의 나머지 값은 첫 판용 기록으로 남김.
- 벡터 막대 색은 모양만 나타낸다(실제 값 아님).

## 수정

```bash
uv run -q --no-project --with 'pandas<3' --with openpyxl --with pillow --with pypdf python pages/agent/all/data/make_facts.py   # 원천이 바뀌었을 때만
python3 pages/agent/all/data/build.py
```
