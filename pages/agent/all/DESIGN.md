# Agent 20일 종합 · Data Engineering 4일 종합

공통 기준: [사이트 DESIGN.md](../../../DESIGN.md). 색 토큰은 setup/docker와 같고, 날짜 색은 --d1~--d4(12/18·12/21·12/22·12/23).

## 구성 (2026-12-22, 공개 전)

- 사용자 요청: 12/23 팀 회고에서 학생들이 이야기 거리를 찾도록 4일을 한눈에. 글이 아닌 모션 그래픽으로 ① 사용한 데이터 이해 ② 어떻게 가공해 어떤 결과물을 만들었나 ③ 데이터 종류별 특징. 회고 질문은 넣지 않는다.
- 위치: `pages/agent/all/`(허브, 사이트 `/agent/`) + `pages/agent/all/data/`(4일 종합, `/agent/data/`). `site.toml [subject_all.agent]`에 하위 페이지와 `public = false`. 공개는 `public = true`로 바꾸고 배포.
- 허브: 20일 띠, 묶음 카드(01 Data Engineering), 날짜별 페이지 목록(손으로 관리 · 묶음이 끝나면 추가).
- 4일 종합 탭 3개(한 페이지 · #data #flow #output):
  - ① 데이터 이해: 원천 15개를 모양 5가지(표 · 나무 · 픽셀 · 시간 축 · 문서) 카드로. 화면에 들어오면 한 번 재생, '다시 보기'.
  - ② 가공 흐름: 정형·비정형 두 갈래 지도 + 10단계(◀ ▶ · 자동 재생).
  - ③ 결과물: 날짜 × (데이터 · 실행 기록 · 문서) 선반, 넘긴 것, 4일 내내 반복된 원칙 4줄.

## 값의 출처

- `make_facts.py`가 nvidia_camp 원천(07_agent/20261218/semester_02_datasets, 20261223/previous_results)에서 실제 값을 뽑아 `facts.json`에 저장 → `build.py`가 template.html에 넣어 index.html을 만든다. 숫자를 손으로 옮겨 적지 않는다.
- 손으로 쓴 값: 12/21 중복 후보 136·초과 68·삭제 0(12/21 README), Wine Q1 88·Q3 107(12/21 요약, facts의 magnesium으로 재계산해 일치), 12/23 테이블 이름(mentor/01_basic/sql/schema.sql), 날짜별 문서 이름(각 날짜 요약·reports 폴더).
- 벡터 칸 색과 검색 결과 줄은 모양만 보여 준다(실제 값·점수 아님, 화면에 표기).

## 수정

```bash
uv run -q --no-project --with 'pandas<3' --with openpyxl --with pillow --with pypdf python pages/agent/all/data/make_facts.py   # 원천이 바뀌었을 때만
python3 pages/agent/all/data/build.py
```
