# Agent 20일 종합 · Data Engineering 4일 종합

공통 기준: [사이트 DESIGN.md](../../../DESIGN.md). 색 토큰은 setup/docker와 같고, 구성 요소 색은 --d1 수집 · --d2 정형 · --d3 문서 · --d5 이미지 · --d4 DB/검색.

## 구성 (2026-12-22, 공개 전)

- 사용자 요청: 12/23 팀 회고에서 학생들이 이야기 거리를 찾도록 4일을 한눈에. 글이 아닌 모션 그래픽으로 ① 사용한 데이터 이해 ② 어떻게 가공해 어떤 결과물을 만들었나 ③ 데이터 종류별 특징. 회고 질문은 넣지 않는다.
- 위치: `pages/agent/all/`(허브, 사이트 `/agent/`) + `pages/agent/all/data/`(4일 종합, `/agent/data/`). `site.toml [subject_all.agent]`에 하위 페이지와 `public = false`. 공개는 `public = true`로 바꾸고 배포.
- 허브: 20일 띠, 묶음 카드(01 Data Engineering) + "4일 종합 보기" 버튼 하나. 날짜별 페이지 링크는 두지 않는다.

## 4일 종합 = 아키텍처 한 장 (2026-12-23 세 번째 판)

- 지난 판(가로축 = 날짜 띠인 파이프라인)도 폐기: "강의 일자별 차이는 중요하지 않다. 배운 내용이 하나의 아키텍처 안에 통합되어 있어야 한다." → 그림에서 날짜를 모두 뺐다.
- 지금 판: 데이터 플랫폼 아키텍처 SVG 한 장. 원천 → **ETL Pipeline 틀**(Extract · Transform · Load) → 사용처(DNN 학습 · Agent 검색 · CNN 학습).
- 원천은 **형태**로 나눈다(정형 CSV·Excel / 반정형 JSON · HTML / 비정형 PDF · 이미지). 수집 방식(API 호출 · 스크래핑 · 파일 다운로드)은 수집기 상자 안에 둔다. "파일" 하나로 묶으면 같은 원천에서 경로가 왜 갈라지는지 안 보이고, HTML(DOM 구조가 있음)과 PDF(글자 위치뿐, 스캔본은 OCR)는 처리가 다르기 때문(2026-12-23 사용자 피드백).
- Transform: 표 Schema 검증 → 정제 → Join·Feature(JSON 평탄화가 여기서 합류) / HTML DOM 본문 추출 · PDF Parsing(OCR) → Chunking(텍스트 + Metadata, 두 갈래 합류) → Embedding / 이미지 OpenCV 전처리 → Labeling. Load: PostgreSQL의 RDB 테이블 + pgvector. 합류하는 상자(Join · Chunking)는 두 줄에 걸쳐 크게 그린다.
- 구성 요소 이름은 4일 교시 제목(`07_agent/2026121*/Day4*_교시별_한줄요약.md`)의 실제 기술 이름.
- 움직임: 조각(표 · JSON · HTML · PDF · 이미지)이 관을 따라 흐른다. 조각은 상자 아래에 그려져 상자를 지날 때 가려지고 상자가 빛난다(= 처리 중), 나오면 모양이 바뀌어 있다. 표는 검증 뒤 중복 행 빨강 → 정제 뒤 이상치가 튀어 나감 → Join에서 JSON이 합쳐져 열이 붙는다. HTML·PDF → 글줄 → (Chunking에서 합류) Chunk → 벡터, 이미지 → 여백 맞춤 → 검수 체크. DB에서 표 사본은 DNN으로, Agent의 질문(?)이 pgvector에 들어가 Top-K 벡터가 돌아온다.
- 그림 아래 "모든 단계에 붙는 것" 줄(원본 보존 · Manifest 실행 기록 · Quality Gate · 재실행 Idempotency): 해당 단계 상자가 빛날 때 같이 켜진다.
- 숫자 없음. 14초 한 바퀴 반복, 재생/정지 한 버튼. 동작 줄이기 설정이면 멈춘 장면으로 시작.
- 휴대폰(44rem 이하)은 같은 좌표를 세로로 돌려 위→아래로 흐른다(P() · 상자 크기 · 틀 좌표만 다름).

## 원천 팝업 (2026-12-23)

- 원천 상자 5개를 누르면(키보드 Enter·Space도) `<dialog>`가 열리고 수업에서 쓴 실제 파일의 일부를 보여 준다. 흘러가는 조각은 움직여서 누르기 어려워 원천 상자만 연다. 휴대폰은 아래에서 올라오는 시트.
- 내용: CSV·Excel = Dry Bean 첫 4행(열 6개) / JSON = USGS 관측 원본(중첩 키 강조) + 평탄화한 열 / HTML = nginx 시작 페이지 태그(본문 부분 강조) + DOM에서 뽑은 본문 / PDF = biber 매뉴얼 1쪽 그림 + 텍스트 추출 앞부분 / 이미지 = Chelsea 원본 + Resize·Padding 224×224.
- 각 팝업 = 원본 모습 → "특징" 한 줄(회고 이야기 거리) → 출처 한 줄. 이용 조건은 `07_agent/*/semester_02_datasets/licenses` 기준(Dry Bean·Iris CC BY 4.0, Chelsea CC0, USGS 연방 저작물, nginx BSD-2, biber GPL/Artistic).
- 가공 상자 전후 비교 팝업은 반응을 보고 정한다.
- 주의: 사이트 빌드(sitebuild/fonts.py)가 페이지 안의 `font-family:`를 모두 바꾸므로, 원본 HTML 견본을 넣을 때 build.py가 `font\u002dfamily`로 적는다(안 하면 JSON이 깨져 그림 전체가 안 나옴).

## 실습 대조 검토 반영 (2026-12-23)

- 4일치 교시 요약·실습 README·코드·12/23 `sql/schema.sql`과 대조해 고침.
- OCR: 실습은 PDF 제목 부분을 그림으로 만들어 회색·Otsu 인식 결과를 비교만 했고 "OCR 결과는 검색용 본문에 합치지 않음". 처음엔 끝이 막힌 점선 갈래로 그렸으나 의미가 안 읽힌다는 피드백으로 그림에서 뺌. 그림은 PDF → PDF Parsing → Chunking만, OCR은 PDF 팝업 특징 문구에서 "스캔 PDF라면 OCR로 읽어야 함, 수업에서는 인식 비교를 연습"으로 설명.
- 이미지: 12/23에 `image_assets` 테이블로 적재됨 → 이미지 줄도 DB를 거쳐 CNN 학습으로. RDB 설명 "정형·문서·이미지". CNN은 1학기에 배운 내용이라 사용처로 유지(사용자 결정).
- Join: 실습의 Join은 라벨 Lookup(다대일 검사) + Group By 집계 → 상자 이름 "Join · 집계". JSON → 평탄화 → Join 흐름은 표준 패턴이라 유지(사용자 결정, GeoJSON 사례로 바꾸지 않음).
- 표 팝업: 12/21~12/23 실습 주 데이터 Iris(품종마다 2행)로 바꾸고, Dry Bean은 DNN으로 이어지는 한 줄만.
- 넣지 않기로 한 것: 문서 작성(계획서·명세서), DB 테이블 세분화, 이용 조건 확인, Scaling.

## 값의 출처

- `make_facts.py`가 nvidia_camp 원천(07_agent/20261218/semester_02_datasets, 20261223/previous_results)에서 실제 값을 뽑아 `facts.json`에 저장 → `build.py`가 template.html에 넣어 index.html을 만든다. 숫자를 손으로 옮겨 적지 않는다.
- build.py는 페이지에 쓰는 값만 넣는다(지금은 작은 고양이 사진 하나). facts.json의 나머지 값은 이전 판 기록으로 남김.
- 벡터 막대 색은 모양만 나타낸다(실제 값 아님).

## 수정

```bash
uv run -q --no-project --with 'pandas<3' --with openpyxl --with pillow --with pypdf python pages/agent/all/data/make_facts.py   # 원천이 바뀌었을 때만
uv run -q --no-project --with 'pandas<3' --with openpyxl --with pillow --with pypdf python pages/agent/all/data/make_samples.py   # 팝업 견본(PDF 쪽 그림·이미지 전처리), 원천이 바뀌었을 때만
python3 pages/agent/all/data/build.py
```

---

## AI Core 3일 종합 (`pages/agent/all/ai-core/`, 2026-12-30)

- 사용자 요청: Day50~52(ML & DNN · CNN & Vision · Sequence & Agent) 3일 내용을 Data Engineering 4일 종합과 같은 스타일의 인터랙티브 아키텍처 한 장으로 묶어 `main`에 반영.
- 위치: `pages/agent/all/ai-core/` (`/agent/ai-core/`). `site.toml`의 `ai-core` 트랙에 `all_path = "agent/ai-core/"`, `all_title = "AI Core 3일 종합"`을 등록하고 `[subject_all.agent]`의 `pages`에 `["ai-core", "AI Core 3일"]`을 추가.
- 색 연속성: Data Engineering 종합과 같은 팔레트 토큰을 유지한다(`--d2` 표·DNN, `--d5` 사진·CNN, `--d1` 시계열·Sequence, `--d4` AI Core 통합 추론·Agent, `--d3` `.pt` 저장 번들).
- 구조: 날짜 표기를 뺀 단일 아키텍처 SVG(`1240×686`, 모바일 `430×1210`). 현장 MLOps 용어(`입력 데이터` → `학습 파이프라인 (Training Pipeline)`: `분할 · 전처리` | `모델 설계 · 학습` | `검증 · 아티팩트` → `모델 서빙`: `추론 서버 (AI Core)`의 `모델 로드`·`스키마 검증 (Pydantic)`·`추론 실행 · 교체/롤백` → `클라이언트 · Agent`: `로컬 · HTTP API` | `LangChain Tool` | `MCP · LangGraph`)를 사용하고, 고유명사를 하단 나열 대신 도식 위 실제 구성요소 자리에 직접 배치한다. 오른쪽은 공통 추론 버스(fan-out)로 3개 호출 경로가 갈라진다.
- 모션: 14초 반복. 전반부(0.2~8.4초)에 세 입력 토큰이 단계마다 모양을 바꾸며 체크포인트(`frozen.pt` · `best.pt` · `<모델>.pt + manifest.json`)로 밀봉되어 AI Core 서비스로 들어가고, 후반부(8.6~13.0초)에 API·Tool·MCP 요청이 공통 추론 버스를 통해 AI Core 서비스로 들어가 `200` 응답으로 돌아온다. 하단 공통 설계 규칙(데이터 누수 방지·train 기준 · 신경망 학습 루프·역전파 · 검증 선정·독립 시험 1회 · 복원 검산·4경로 동등성)이 해당 단계에 맞춰 켜진다.
- 상세 팝업 10종 (16개 상자 전체 클릭 가능): 모든 팝업을 **"이 단계의 목적 → 안의 방법별 정의와 역할 → 방법 간 차이(실측/실물) → 핵심 차이"** 구조로 통일했다. 원천 입력 3개(Dry Bean 원본과 `SEKER` 1행 `StandardScaler` 전후 비교·품종 불균형, Chelsea `Resize(256) → CenterCrop(224)` 비교와 10범주, 독일 전력 28일 윈도 실측 SVG 차트), 분할·전처리 3종 비교 1개(표준화 `0.9489 vs 0.0593`·SHA-256/train 증강·시간순/요일 `sin·cos`, 클릭한 상자 강조), 모델 설계·학습 3개(Day50 ML vs DNN vs `MyNet_B` 시험표 + Path A/B 첫 층 기울기 2.1배 대조, Day51 직접 CNN vs `ResNet18 head` vs `layer3·4`/전체 `fine-tuning` 4전략 비교표, Day52 7일 기준선 vs RNN vs LSTM vs Transformer 기억 방식·MAE 비교표), 검증·아티팩트 3종 비교 1개(지표 선택 이유·아티팩트 패키징, 클릭한 상자 강조), 모델 서빙 1개(`Lifespan` 로드·`Pydantic` 검증·`Core.invoke` 교체/롤백 + 실제 `POST /ai-core/predict` 요청/응답 JSON), 클라이언트·Agent 3종 비교 1개(로컬·HTTP vs LangChain `@tool` vs MCP `stdio` 역할·적용 상황 + 4경로 동등성 실측, 클릭한 상자 강조). 예외·단서(Day52 `MyCNN_v4` 기본 연결, causal mask·시드·공휴일, Chelsea 로드 검산값)는 하단 참고 영역으로 분리했다. 모든 수치는 `make_facts.py`가 Day50~52 로컬 원천·실습 CSV·강의 HTML에서 추출해 `facts.json`에 저장한다.
- 수정 명령 (`site` 폴더에서):

```bash
uv run -q --no-project --with pillow python pages/agent/all/ai-core/make_facts.py   # 원천이 바뀌었을 때만
python3 pages/agent/all/ai-core/build.py
```
