# Day34 강의구조와 핵심설명 · AI Agent Engineering Review & Team Project Management

- 원자료: `Day34_20261203.html` · 2026.12.03 (목) · Day 34 · 생성형 AI·LLM 및 RAG 엔지니어링
- 범위: 표지·목차 2개, 12교시 81개 화면. 총 83개 화면
- 교시는 HTML의 Chapter 01~12에 대응하며 교시 제목은 `chapters[].name` 원문 표기
- 교시 아래 학습 주제와 ‘도입’ 묶음은 정리를 위해 붙인 편집 표현. 화면 제목은 원문 유지

## 강의 목차

```text
AI Agent Engineering Review & Team Project Management
├─ 도입
│  ├─ AI Agent Engineering Review & Team Project Management
│  └─ 목차
├─ 1교시 · AI 기반 Frontend 구현
│  ├─ 두 가지 구현 방식
│  │  ├─ AI를 활용한 Frontend 개발 · Day33 복습
│  │  ├─ 방식 01 · FastAPI 소스코드를 AI에게 제공
│  │  └─ 방식 02 · API 명세서와 Wireframe으로 Frontend 구현
│  ├─ API 명세와 Wireframe
│  │  ├─ 보고서 CRUD · API 명세서의 핵심
│  │  └─ Wireframe · 실제 사용자가 조작할 화면
│  ├─ 검증과 정적 파일 제공
│  │  ├─ Frontend 검증 · 화면이 아니라 실제 CRUD가 기준
│  │  └─ FastAPI · static 폴더는 어떻게 Frontend가 되는가?
│  └─ 실습
│     └─ 공통 개인 실습 · 두 가지 방식으로 Frontend 구현
├─ 2교시 · 기술 종합정리
│  ├─ 전체 지도
│  │  └─ 전체 지도 · 지금까지 배운 기술은 어디에 쓰이는가?
│  ├─ Python과 Data Analysis
│  │  ├─ Python · VS Code에서 프로젝트 구조 읽기
│  │  └─ Data Analysis · 실제 CSV를 먼저 눈으로 읽기
│  ├─ ML·DL·Vision
│  │  ├─ Machine Learning · 학습과 일반화
│  │  ├─ 평가지표 · 같은 정확도라도 업무 위험이 다르다
│  │  ├─ Deep Learning · Training과 Inference를 구분
│  │  └─ Vision AI · 입력과 출력으로 모델을 구분
│  └─ LLM과 기술 선택
│     ├─ LLM · Prompt, Context, Token과 Tool
│     └─ 문제에 맞는 기술 선택 · Agent가 항상 필요한가?
├─ 3교시 · AI Agent Architecture & Review
│  ├─ 서비스 구조
│  │  ├─ 전체 지도 · Day33 Report Agent Service
│  │  └─ Logical Layer와 Deployment Architecture
│  ├─ RAG 흐름
│  │  ├─ Indexing과 Query-time Retrieval은 다른 흐름
│  │  └─ RAG Pipeline · 검색된 후보가 그대로 답변 근거는 아니다
│  └─ Agent 실행 제어
│     ├─ Direct RAG와 Agent · 실행 제어의 차이
│     └─ 5개 Tool과 실행 범위 · 모델의 제안과 실제 실행
├─ 4교시 · Git & GitHub
│  ├─ 형상관리와 Git 영역
│  │  ├─ Git과 GitHub · 형상관리는 협업의 기반
│  │  └─ Working Tree → Staging → Local → Remote
│  ├─ Branch와 Merge
│  │  ├─ 팀 Branch 전략 · main / dev / feat/*
│  │  ├─ Merge 원리 · Fast-forward와 3-way Merge
│  │  └─ Git 명령 · 기능 Branch를 만들고 Push하기
│  ├─ PR·Conflict·Review
│  │  ├─ Pull Request · 검토할 변경을 팀에 전달
│  │  ├─ Merge Conflict · 코드의 의도를 통합한다
│  │  ├─ Code Review · AI 생성 코드도 동일한 기준으로 검토
│  │  └─ 병합 수행 예시 · 작은 저장소에서 Merge Conflict
│  └─ 실습
│     └─ 공통 팀 실습 · GitHub Repository 구축
├─ 5교시 · Waterfall & Agile
│  ├─ 두 가지 개발 접근
│  │  ├─ Waterfall Model · 단계별 완료 기준
│  │  ├─ Agile · 변화에 대응하며 작동하는 결과를 전달
│  │  └─ Iterative & Incremental · PoC → MVP → Product
│  ├─ 방법론 선택과 적용
│  │  ├─ Waterfall vs Agile · 상황에 따른 선택
│  │  └─ 개발 방법론 적용 · 검색 품질이 예상보다 낮다면?
│  └─ SDLC 산출물
│     └─ SDLC 산출물 · 무엇을 만들고, 어떻게 검증할 것인가?
├─ 6교시 · Scrum & Kanban
│  ├─ Scrum 구성
│  │  ├─ Scrum · 하나의 Product Goal을 향한 반복 학습
│  │  ├─ Scrum Team · 세 가지 Accountability
│  │  ├─ Scrum Events · 회의의 목적을 구분한다
│  │  └─ Scrum Artifacts와 Commitments
│  ├─ Kanban
│  │  └─ Kanban · 일을 시작하는 것보다 끝내는 것
│  └─ 팀 프로젝트 적용
│     └─ 10일 프로젝트에서의 Scrum/Kanban 활용
├─ 7교시 · AI 프로젝트 5대 직무 & 4인 팀
│  ├─ 5가지 직무 개요
│  │  └─ AI 프로젝트의 5가지 주요 직무 · 책임과 협업
│  ├─ PM과 기획자
│  │  ├─ PM · 프로젝트 목표를 실제 결과로 만드는 역할
│  │  ├─ PM의 하루와 의사결정 · 실제 상황에서 무엇을 할까?
│  │  └─ 기획자 · 사용자 문제를 개발 가능한 요구사항으로
│  ├─ 기술 직무
│  │  ├─ Data Engineer · 사용할 수 있는 데이터의 제공 책임
│  │  ├─ AI Engineer · 모델·검색·분석 기능의 품질
│  │  └─ Agent Engineer · 업무 Tool과 서비스를 통합하는 책임
│  └─ 팀 구성
│     └─ 4인 팀 업무 분담 · 주 담당과 공동 책임
├─ 8교시 · AI Data Acquisition · 핵심
│  ├─ 데이터 종류와 수집
│  │  ├─ AI 데이터의 종류 · 무엇을 확보해야 하는가?
│  │  └─ Data Acquisition · 대표적인 데이터 수집 방법
│  └─ 데이터 선정
│     └─ 데이터 선정 · 착수 전 최소 확인 기준
├─ 9교시 · Jira & Backlog
│  ├─ Jira 구조와 업무 정의
│  │  ├─ Jira · 일정표보다 먼저 업무의 구조를 만든다
│  │  └─ User Story · 사용자 가치와 완료 기준
│  ├─ 계획과 일정
│  │  ├─ Backlog와 Board · 계획과 실제 작업을 연결
│  │  └─ 일정관리 · 의존관계와 추정의 차이
│  ├─ GitHub 연결
│  │  └─ Jira ↔ GitHub · 요구사항부터 코드와 테스트까지
│  └─ 실습
│     └─ Jira 업무 등록 및 협업 수행 예시
├─ 10교시 · Project Management
│  ├─ 범위와 위험
│  │  ├─ Scope & MVP · 작은 서비스부터 완성한다
│  │  └─ Risk Management · 위험을 미리 발견하고 대응
│  ├─ 일정
│  │  └─ 10일 일정 · 일자별 핵심 산출물과 의존관계
│  └─ 품질과 통합
│     ├─ Quality & Evaluation · Agent 품질은 한 가지 점수가 아니다
│     └─ Communication & Integration · 매일 작은 결과를 통합
├─ 11교시 · Project Topic & MVP
│  ├─ 필수 범위와 평가 기준
│  │  ├─ 1차 팀 프로젝트 · 자유 주제와 공통 필수 범위
│  │  └─ 프로젝트 주제 평가 기준 · 세 관점은 독립적
│  ├─ 난이도별 주제 후보
│  │  ├─ Basic · 기존 기술로 완성 가능한 업무형 Agent
│  │  ├─ Intermediate · 분석 및 복수 데이터 통합
│  │  ├─ Advanced · AI 모델 추론을 Agent Tool로 연결
│  │  └─ AI Agent Project Explorer · 관심 조건으로 탐색
│  ├─ 난이도 조정과 Tool 설계
│  │  ├─ 난이도별 Architecture · 기능이 어디에 추가되는가?
│  │  ├─ 동일 주제에서 난이도를 조정하는 방법
│  │  └─ 현업 예시 · 금융·Vision·제조 Agent의 Tool 설계
│  └─ 주제 확정
│     ├─ 주제 타당성 · 10일 내 데이터와 MVP를 확보할 수 있는가?
│     └─ 주제 선정과 포트폴리오 · 기술보다 검증 가능한 가치
└─ 12교시 · Team Kick-off Meeting
   ├─ 킥오프 진행
   │  ├─ 12교시 · Team Kick-off Meeting (50분)
   │  └─ Kick-off Meeting · 자유롭게 이야기할 주제
   └─ 다음 날 안내
      └─ 12월 4일 · 1차 팀 프로젝트 착수 안내
```

## 핵심 설명

### 도입

##### AI Agent Engineering Review & Team Project Management

- Day31~33 AI Agent 서비스 복습과 1차 팀 프로젝트 관리 방법을 다루는 Day34 표지

##### 목차

- Frontend 구현 복습 → 기술 종합정리 → Agent 구조 복습 → Git·방법론·Scrum → 직무·데이터 → Jira·PM → 주제 선정 → 킥오프 순서의 12개 Chapter 구성
- 공통 서비스 기술은 LLM API · LangChain · FastAPI · PostgreSQL · Vanilla JS

### 1교시 · AI 기반 Frontend 구현

#### 두 가지 구현 방식

##### AI를 활용한 Frontend 개발 · Day33 복습

- 완성된 FastAPI Backend에 AI로 만든 Frontend를 연결하는 구조 복습
- AI에게 주는 정보에 따라 구현 방식이 달라짐
- 방식 01은 구현 코드 기반, 방식 02는 API 명세서·Wireframe 기반 계약 방식
- 오늘 실습 대상은 보고서 CRUD만 해당, RAG·Agent·Indexing 기능은 제외
- AI가 구현해도 요구사항·계약·검증의 책임은 개발자에게 있음

##### 방식 01 · FastAPI 소스코드를 AI에게 제공

- `backend/app/api/reports.py` 전체를 AI에게 제공해 URL·Method·JSON 구조를 파악하게 하는 방식
- 생성 대상은 `static/index.html`, `static/styles.css`, `static/app.js` 세 파일
- Vanilla JS `fetch`와 상대 URL `/api/v1/reports` 사용, 서버 수정 금지
- 방식 01에서는 API 명세서·Wireframe을 입력하지 않음
- `.env`·비밀정보·실제 회사 문서는 AI에 제공하지 않음
- AI가 예상한 필드와 실제 응답을 비교하고 Backend 변경으로 오류를 숨기지 않음

##### 방식 02 · API 명세서와 Wireframe으로 Frontend 구현

- API 명세서는 Method·URL·Query·요청 Body·Response JSON·오류 규칙을 전달
- Wireframe PNG는 목록·검색·상세·등록·수정 폼과 버튼 배치를 전달
- 방식 01과 별도의 새 AI 대화에서 수행
- Python 코드 전체를 주지 않고 계약만으로 구현해 계약의 충분성과 정확성 확인
- 명세에 없는 API·Mock 데이터·AI 기능 추가 금지

#### API 명세와 Wireframe

##### 보고서 CRUD · API 명세서의 핵심

- Day33 등록·조회·수정·삭제 계약 재사용, prefix `/api/v1`
- `GET /reports`는 `category_code`·`keyword`·`page`·`page_size`로 목록 조회, `rows`·`total` 반환
- `GET /reports/{id}`는 `content`·`overview`·`details`·`revision`·`editable` 반환
- `POST /reports`는 ReportDraft로 등록, 201과 상세 반환
- `PUT /reports/{id}`는 전체 Draft와 현재 `revision`으로 수정, 200 반환
- `DELETE /reports/{id}?revision=1`은 실제 revision으로 삭제, `deleted=true` 반환
- 공통 Draft 필드는 `category_code`·`title`·`author`·`content`·`overview`·`details`, 6종 유형별 `details` 키 모두 필요
- 수정·삭제는 GET 상세의 실제 `report_id`와 `revision` 사용, 유형 변경 금지
- `editable=false`이면 수정·삭제 버튼 비활성화
- 오류 코드는 입력 오류 422, 조회 전용 403, 부재 404, 충돌 409
- 실패한 작업을 성공으로 표시하지 않음, Swagger `/docs`로 실제 계약 확인

##### Wireframe · 실제 사용자가 조작할 화면

- 왼쪽은 검색·유형 필터·조회·신규 등록과 서버가 반환한 목록·실제 ID 표시
- 오른쪽은 제목·작성자·본문·개요·유형별 필드 입력과 저장·삭제·취소·실패 메시지
- `Wireframe.png`는 방식 02에서 AI에 첨부
- 색상·스타일은 자유, 기능과 입력 필드는 계약과 일치
- Wireframe은 화면 구조 계약이며 실제 API 기능을 대체하지 않음

#### 검증과 정적 파일 제공

##### Frontend 검증 · 화면이 아니라 실제 CRUD가 기준

- 보기 좋은 화면과 실제 Backend 반영은 별개
- 목록·조회는 `GET` 결과가 화면에 반영되는지 Network에서 확인
- 등록은 201과 새 `report_id`, `revision=1`, 목록 표시가 완료 기준
- 수정은 200과 내용 변경, revision 증가가 완료 기준
- 삭제는 200과 목록 제거, 다시 GET하면 404가 완료 기준
- 422·403·409 등 실패는 오류 메시지로 표시하고 성공처럼 처리하지 않음
- 방식 01은 코드에서 계약을 빠르게 파악하지만 입력 스크립트와 구현 구조에 의존
- 방식 02는 명세·Wireframe 합의로 병행 구현이 가능하지만 명세 누락·오류가 통합 실패로 이어짐

##### FastAPI · static 폴더는 어떻게 Frontend가 되는가?

- 파일시스템 경로(`directory`)와 브라우저 URL(mount path)은 별개
- `Path(__file__).resolve().parents[1]`은 `backend/` 절대경로, `ROOT.parent`는 `mentee/` 또는 `mentor/`
- `front_root / 'static'`으로 실제 파일 폴더 선택
- `app.mount('/static', StaticFiles(..., html=True))`로 URL과 폴더 연결, `html=True`는 디렉터리의 `index.html` 제공
- `RedirectResponse('/static/')`로 `/` 접속 시 `/static/` 이동, CSS·JS는 상대경로로 읽음
- 폴더명 `static`은 강제 규칙이 아님
- 공통 실습은 기존 `static/`을 그대로 사용, 경로 변경은 팀 프로젝트에서만 합의
- URL까지 바꾸려면 mount 첫 인자와 `RedirectResponse`를 함께 변경, API 경로는 유지

#### 실습

##### 공통 개인 실습 · 두 가지 방식으로 Frontend 구현

- 난이도 구분 없이 전원이 두 방식을 독립적으로 수행
- 제공된 Backend·`.env`·`outputs`는 수정·교체하지 않음
- README대로 Backend 실행 후 `/docs`에서 계약 확인
- 방식 01 결과를 `static/` 세 파일에 저장·실행한 뒤 프로젝트 외부에 보관
- 방식 02 결과로 같은 `static/` 세 파일 교체
- 같은 URL에서 `Ctrl+F5` 후 실제 CRUD와 Network를 검증·비교
- 정답 확인은 `mentor/static/`의 세 파일만 복사

**핵심:** AI가 만든 Frontend의 완성 기준은 화면 모양이 아니라 실제 Backend에 대한 CRUD 요청·응답과 오류 처리 결과

### 2교시 · 기술 종합정리

#### 전체 지도

##### 전체 지도 · 지금까지 배운 기술은 어디에 쓰이는가?

- 기술 이름보다 하나의 서비스에서 각 기술이 맡는 책임을 정리하는 지도
- 모든 시스템에 모든 기술을 넣지 않고 사용자 문제에 필요한 기술만 선택

#### Python과 Data Analysis

##### Python · VS Code에서 프로젝트 구조 읽기

- Explorer에서 폴더별 책임을 먼저 파악하고 파일의 실제 참조 코드와 역할 확인
- `app/main.py`에서 시작점을 찾고 api → services/agent → tools → db/rag → static 순으로 책임 연결
- Day33_v2 참조 코드 기반 교육용 재현이며 팀 프로젝트 폴더 구조를 강제하지 않음

##### Data Analysis · 실제 CSV를 먼저 눈으로 읽기

- 모델 학습 전에 열 이름·값 형태·결측·중복·단위를 먼저 확인
- 예시 CSV에서 제목 결측, `index_status` 범주형, `embedding_fresh` 불리언, 백업본 중복 가능성 발견
- 결측 행은 제외 또는 원본 보완 요청
- 중복은 hash·revision 비교로 판단
- 범주는 허용 값 목록 정의, 타입은 dtype 변환 규칙 기록
- 날짜는 datetime 변환과 오류 행 확인

##### Machine Learning · 학습과 일반화

- 목표는 훈련 데이터가 아닌 새 데이터에서도 동작하는 모델
- Train은 파라미터 학습, Validation은 모델·설정 선택, Test는 최종 성능 평가
- 업무별 기술과 지표 예시는 매출 예측 Regression(MAE/RMSE), 불량 여부 Classification(Precision/Recall/F1), 문서 그룹 Clustering
- Scaler·Imputer 등 학습되는 전처리도 Train에서만 fit
- Test를 보며 하이퍼파라미터를 반복 조정하면 독립 평가가 아님
- 학습 점수와 검증 점수의 차이는 과적합 진단 단서

##### 평가지표 · 같은 정확도라도 업무 위험이 다르다

- Confusion Matrix는 실제 정답과 예측을 교차 집계한 TP/FP/FN/TN 표
- Precision은 양성 예측의 정확성, Recall은 실제 양성을 찾은 비율, F1은 두 값의 조화평균
- 지표는 업무에 맞게 선택하고 의료·보안 등은 오류 유형과 실제 영향도 별도 평가

##### Deep Learning · Training과 Inference를 구분

- 학습은 Forward → Loss → Backward → Optimizer로 파라미터를 갱신하는 과정
- Training은 `model.train()`, `loss.backward()`, `optimizer.step()`, 검증은 별도 수행
- Inference는 고정된 모델을 `model.eval()`과 `torch.inference_mode()` 등으로 사용
- `eval()`만으로 Gradient 계산이 꺼지지 않음
- 구조별 활용은 ANN 정형 데이터, CNN 이미지, RNN/LSTM 시퀀스, Transformer 문장·시퀀스 표현
- Agent Tool로 쓸 때는 검증된 추론 기능과 전처리 계약 제공

##### Vision AI · 입력과 출력으로 모델을 구분

- OpenCV는 이미지 → 변환 이미지
- Classification은 이미지 → Class/Score
- Detection(YOLO 등)은 이미지 → Box/Class/Score
- OCR은 이미지 → Text/위치, VLM은 이미지+질문 → Text
- 출력 형태에 따라 Agent Tool 계약도 달라짐
- Bounding Box가 필요한 문제인지 분류 결과나 문자만 필요한 문제인지 먼저 판단

##### LLM · Prompt, Context, Token과 Tool

- Prompt는 작업 지시와 입력, Context는 이번 요청에 제공하는 정보, Token은 모델의 처리 단위
- Context Engineering은 필요한 정보만 선택하고 출처와 길이를 관리하는 작업
- Context에 넣은 정보는 모델 가중치 학습과 다름
- Tool Calling에서 모델은 함수 이름과 인수를 제안할 뿐 실제 실행하지 않음
- 애플리케이션이 인수·권한·실행 한도를 검사한 뒤 실제 함수를 호출하고 결과를 재입력
- 유창한 답변이 실제 SQL 실행이나 근거의 정확성을 보장하지 않음

#### LLM과 기술 선택

##### 문제에 맞는 기술 선택 · Agent가 항상 필요한가?

- 업무의 입력·출력·판단이 얼마나 정해져 있는지로 기술 선택
- 정해진 ID의 등록 상태는 SQL과 일반 REST API
- 문서 기반 근거 질의는 RAG
- 검색·상태 조회를 선택·조합하는 업무는 Agent + Tool
- 객체 위치 검출은 Vision Detection, 수치 예측은 Regression·시계열 모델
- Agent는 실제 업무 도구를 선택·조합해야 할 때 가치가 커짐

**핵심:** 기술은 이름이 아니라 업무의 입력·출력과 검증 방식에 맞춰 선택

### 3교시 · AI Agent Architecture & Review

#### 서비스 구조

##### 전체 지도 · Day33 Report Agent Service

- 읽기 전용 Day33_v2 프로젝트의 대표 Agent 호출 관계 복습, 34개 참조 파일 연결
- Browser → FastAPI → AgentService → RAG Tool·SQL Tools → Repository → PostgreSQL/pgvector 흐름
- 모델 호출은 외부 LLM API, Runtime은 공용 객체 조립·관리
- 논리적 지도이며 모든 요청이 모든 경로를 실행하지 않음
- 팀의 담당 영역과 다른 영역을 잇는 계약을 생각해 보는 질문 포함

##### Logical Layer와 Deployment Architecture

- Layer는 코드 책임, Deployment는 프로그램이 실행되는 위치
- Browser는 HTML/CSS/JS·Fetch로 실제 HTTP 요청과 DOM 담당
- Python Process는 FastAPI·Runtime·Agent·RAG와 API 계약·오류·수명 담당
- PostgreSQL Process는 기존 DB·pgvector·SQL과 Index 적격 판단 담당
- CUDA GPU는 Embedding·Reranking, 외부 LLM은 Chat Model 담당
- Frontend는 DB·LLM Key를 직접 다루지 않음
- Same-Origin은 인증·인가를 대체하지 않음

#### RAG 흐름

##### Indexing과 Query-time Retrieval은 다른 흐름

- Indexing은 문서 수집 → Parsing → Chunk/Overview → Embedding → Vector 저장 → 출처·revision 관리의 사전 준비
- Query-time은 질문 Embedding → pgvector 후보 검색 → Cross-Encoder Reranking → Context → LLM의 질문별 흐름
- 기존 `report_embeddings` Overview Vector(384) 사용, 질문은 E5 `query:` 접두와 정규화
- 후보 검색은 SQL 적격·Category·거리 조건 적용
- 읽기 전용 D33_v2는 기존 Index 재사용
- CRUD/Indexing 확장판도 명시적인 Indexing 요청으로만 갱신하고 질문마다 재색인하지 않음

##### RAG Pipeline · 검색된 후보가 그대로 답변 근거는 아니다

- 검색 후보·재정렬 후보·최종 Context·응답 Citation은 서로 다른 집합
- Citation은 답변에 사용한 확인 가능한 근거 표시
- ID가 있다고 내용이 맞는 것은 아님
- Citation ID 일치 검사는 형식·범위 확인이며 근거 충실성은 별도 평가

##### Direct RAG와 Agent · 실행 제어의 차이

- Direct RAG는 고정된 Pipeline, Agent는 모델이 Tool을 선택하는 Loop
- Day33 Agent는 요청별 독립 실행(`checkpointer=False`)
- Memory·MCP·LangGraph 직접 구현은 이후 교육 범위

#### Agent 실행 제어

##### 5개 Tool과 실행 범위 · 모델의 제안과 실제 실행

- AgentService는 TaskSpec과 RequestScope로 지원 업무와 인수 범위 관리
- TaskSpec·RequestScope는 Day33 구현의 명칭이며 Agent 표준 명칭은 아님
- `rag_search`는 공유 `RagService.run` 실행, `answer`·`sources` 반환
- `lookup_status`는 Repository 상태 조회, `index_status`·`embedding_fresh` 반환
- `search_by_title`은 제목 포함 검색, `rows` 최대 5개 반환
- `get_report_detail`은 ID 상세 조회, `preview`·`truncated` 반환
- `count_reports_by_category`는 Category별 COUNT, 0건 포함 `rows` 반환
- TaskSpec은 지원 문장 범위 규칙이며 범용 의도 분류나 사용자 인증·인가 기능이 아님

**핵심:** 모델의 Tool 호출은 제안이며 실행 범위 검사와 실제 실행·검증은 애플리케이션 책임

### 4교시 · Git & GitHub

#### 형상관리와 Git 영역

##### Git과 GitHub · 형상관리는 협업의 기반

- Git은 로컬 변경 이력을 관리하는 분산 버전 관리 도구
- GitHub는 원격 Repository·PR·리뷰·Branch 보호·GitHub Actions를 제공하는 협업 플랫폼
- 형상관리는 코드·설정·계약·문서의 버전과 변경을 추적·통제하는 활동
- 작업 PC Local → Remote → PR·Test → dev/main 기준점 흐름
- 파일을 메신저로 주고받는 대신 변경 단위와 이유를 추적

##### Working Tree → Staging → Local → Remote

- `git status`·`git diff`로 상태와 Stage 전 변경 확인
- `git add <파일>`로 Commit에 포함할 변경을 Stage
- `git diff --cached`로 Stage된 변경 검토
- `git commit`은 로컬 이력 기록, `git push`는 원격 Ref 업데이트 요청
- `git fetch`는 원격 이력을 가져올 뿐 현재 Branch에 자동 병합하지 않음
- Commit과 Push는 다른 작업
- `git add .` 전에 민감정보·큰 파일 검사

##### 팀 Branch 전략 · main / dev / feat/*

- main은 검증된 데모·릴리스 기준점
- dev는 일상적 통합과 회귀 검증
- `feat/AGENT-12-rag-search`처럼 한 업무 단위의 짧은 기능 Branch
- `fix/AGENT-21-error`는 결함 재현과 최소 수정
- 이 전략은 팀 합의안이며 Branch 이름이 품질·권한을 보장하지 않음

#### Branch와 Merge

##### Merge 원리 · Fast-forward와 3-way Merge

- 대상 Branch가 작업 Branch의 조상이면 Fast-forward, 새 Commit 없이 포인터만 이동
- 양쪽에 각각 Commit이 있으면 공통 조상과 두 변경을 비교하는 3-way Merge
- 같은 부분이 충돌하면 자동 병합 중단 → 사람 해결 → 테스트 → Commit
- `--ff-only`는 Fast-forward가 불가능하면 거절
- GitHub의 Squash 등 병합 방식은 프로젝트 설정에 따라 다름

##### Git 명령 · 기능 Branch를 만들고 Push하기

- `git switch dev` → `git pull --ff-only origin dev`로 기준 Branch 최신화
- `git switch -c feat/...`로 기능 Branch 생성 후 담당 기능 수정
- `git diff` → `git add` → `git diff --cached` → `git commit` → `git push -u origin feat/...` 순서
- dev가 로컬에 없으면 `git fetch origin` 후 `git switch --track origin/dev`
- `pull --ff-only` 실패 시 작업을 보존하고 이력 차이를 팀과 확인
- 실제 GitHub Repository와 접근 권한 필요, 팀 기준점에 직접 Push하지 않음

#### PR·Conflict·Review

##### Pull Request · 검토할 변경을 팀에 전달

- PR은 변경의 검토·협의·병합 요청이며 Merge 명령 자체가 아님
- base는 변경을 받을 Branch, compare는 작업한 Branch, 팀 프로젝트는 보통 base=dev, compare=feat/*
- Title·Description은 무엇을 왜 바꾸는지 기록
- Files changed에서 실제 수정 파일과 diff 확인
- Reviewers·Checks로 검토자와 테스트·규칙 통과 여부 확인
- Merge button은 충돌과 리뷰 완료 여부 확인 후 사용
- Reviewer·테스트 증거·관련 Jira Key 기록, 메뉴는 버전과 권한에 따라 다름

##### Merge Conflict · 코드의 의도를 통합한다

- 같은 부분을 서로 다르게 수정하면 Git이 최종 내용을 결정하지 못해 병합 중단
- HEAD·병합할 Branch·공통 조상의 차이를 이해하고 의미상 올바른 코드 합의
- 마커만 삭제하면 의미상 버그가 남을 수 있음
- 해결 후 `git diff`, `pytest` 등 테스트를 거쳐 `git add`·`git commit`

##### Code Review · AI 생성 코드도 동일한 기준으로 검토

- 작동하는 것처럼 보이는 코드보다 변경 범위와 실제 동작 확인
- 요구사항은 Jira Story·Acceptance Criteria로 확인
- 영향 범위는 `git diff`·보호 파일·API Schema로 확인
- 실행은 정상·오류·회귀 테스트 결과로 확인
- 보안 검토는 `.env`·API Key·원문·로그 제외 여부
- CI는 자주 통합하며 자동 빌드·테스트로 기존 기능 손상 여부를 확인하는 활동
- `.gitignore`는 이미 추적된 파일에 자동 적용되지 않음
- 비밀이 Commit되면 `.gitignore`만으로 해결되지 않고 키 폐기·재발급과 이력 정리 등 조직 절차 필요

##### 병합 수행 예시 · 작은 저장소에서 Merge Conflict

- Day33 프로젝트와 분리된 새 빈 폴더에서 충돌과 해결을 직접 수행하는 예시
- main 기준 Commit 후 dev와 feat/demo에서 같은 `config.txt` 값을 다르게 수정해 충돌 발생
- 팀 합의안으로 파일 수정 → `git add`·`git commit` → `git log --oneline --graph --all`로 확인
- 병합 중 취소는 깨끗한 시작 상태에서 `git merge --abort`
- 로컬 병합과 GitHub PR 리뷰는 서로 다른 활동

#### 실습

##### 공통 팀 실습 · GitHub Repository 구축

- 4교시 설명 직후 25분, 4인 팀 전원 공통, 난이도 구분 없음
- Repository는 이후 팀 프로젝트에 계속 사용
- 팀 대표가 Repository 생성·팀원 초대, Private 권장
- Clone 후 main·dev 구성, 팀 대표가 세 파일의 초기 기준점 Push
- 각자 feat Branch에서 수정 → Commit → Push
- PR → 동료 Review → Merge → Pull로 전원 dev 최신화, 검토 후 main 통합
- 필수 파일은 `README.md`·`CONTRIBUTING.md`·`.gitignore` 세 개
- 담당은 A README 프로젝트 소개, B README 팀 소개, C CONTRIBUTING 협업 규칙, D `.gitignore`
- 별도 실습용 폴더나 소스코드는 만들지 않음, 디렉터리 구조·주제·직무는 팀 자율, 미정 항목은 TBD

**핵심:** 작은 변경을 Branch에서 만들고 PR 리뷰와 테스트를 거쳐 통합하며 비밀정보는 Commit하지 않음

### 5교시 · Waterfall & Agile

#### 두 가지 개발 접근

##### Waterfall Model · 단계별 완료 기준

- 단계를 순차 진행하고 각 단계 산출물을 검토·승인한 뒤 다음 단계로 넘어가는 접근
- 요구사항 단계 산출물은 SRS
- 설계 단계 산출물은 SDS
- 구현 단계 산출물은 소스코드와 버전·변경 이력
- 테스트 단계 산출물은 시험결과보고서(STR), 실제 결과·결함·미검증 항목 기록
- 인수·운영 단계 산출물은 인수결과보고서, 인수 기준 충족 여부와 운영 인계 기록
- 변경 시 영향 분석과 승인 후 관련 산출물 갱신
- 문서 명칭과 승인 주체는 조직마다 다를 수 있음

##### Agile · 변화에 대응하며 작동하는 결과를 전달

- Agile은 도구나 회의 이름이 아니라 가치와 원칙에 기반한 접근
- 계획 → 설계·구현 → 검증 → 작동하는 Increment 전달 → 피드백 → 다음 반복 계획 조정
- Iterative는 같은 기능을 반복 검증하며 품질 개선, 예: 검색 v1 → v2 → v3
- Incremental은 기존 기능을 유지하며 검증된 기능 추가, 예: RAG → RAG+SQL → RAG+SQL+UI
- Agile은 문서와 계획을 없애는 방법이 아님

##### Iterative & Incremental · PoC → MVP → Product

- PoC는 기술적 가능성 검증, 예: 샘플 보고서 3~5건으로 검색·근거 반환 확인
- MVP는 핵심 사용자 가치 검증, 예: 검색·상태 조회 Tool과 API·간단 UI·실패 처리
- Product는 일상 업무의 안정적 사용 검증, 예: 권한·운영 데이터·모니터링·회귀 검증·배포
- 단계마다 실험·피드백·개선 반복
- 제품 성숙도 설명이며 모든 프로젝트가 세 단계를 고정 순서로 한 번씩 통과한다는 뜻은 아님

#### 방법론 선택과 적용

##### Waterfall vs Agile · 상황에 따른 선택

- 프로젝트의 불확실성과 관리 요구에 따라 선택
- Waterfall은 요구사항이 초기에 안정적이고 인수 규격·규제·계약이 명확할 때 유리
- Agile은 요구 변화·실험·불확실성이 크고 작은 기능을 빠르게 검증할 때 유리
- Waterfall의 대표 위험은 통합·피드백 지연
- Agile의 대표 위험은 우선순위 혼란과 DoD 부재
- AI 프로젝트에서도 개인정보·보안·배포 승인은 Waterfall식 관리, 기능 실험과 품질 개선은 Agile 방식
- 팀 프로젝트는 작은 목표의 반복 개발과 공통 설계·검증 기준을 함께 사용

##### 개발 방법론 적용 · 검색 품질이 예상보다 낮다면?

- 상황은 문서 1,000건 중 표·제목 파싱 오류로 Recall@k가 낮고 UI만 완성된 경우
- 원인을 파싱·검색·생성으로 분리
- MVP 문서 범위를 줄이고 표 처리 개선과 재평가를 우선순위에 반영
- Gold 평가로 실패 발견 → 원인 분석 → Backlog·Scope 변경 합의 → 동일 조건 재검증
- AI 성능 실패를 숨기지 않고 측정 결과로 범위와 일정 변경 결정

#### SDLC 산출물

##### SDLC 산출물 · 무엇을 만들고, 어떻게 검증할 것인가?

- SDLC는 기획부터 요구·설계·개발·검증·배포·운영까지의 활동 체계
- 기획은 Plan·WBS, 요구는 SRS, 설계는 SDS·API, 개발은 Code·PR, 검증은 TC·STR, 운영은 README
- WBS는 작업 분해, SRS는 요구, SDS는 구현 설계, STP는 테스트 계획
- TC는 개별 테스트 케이스, STR은 시험 결과, RTM은 요구사항 추적표
- 요구사항 추적·변경관리·형상관리는 전 단계 공통 활동
- 개발 생명주기는 한 방향으로만 흐르지 않으며 Agile에서도 필요한 계약과 증거 유지

**핵심:** 방법론은 불확실성과 관리 요구에 맞춰 고르고 어느 방식이든 계약·검증 증거는 유지

### 6교시 · Scrum & Kanban

#### Scrum 구성

##### Scrum · 하나의 Product Goal을 향한 반복 학습

- Scrum은 복잡한 제품 문제를 다루는 경량 Framework, 투명성·검사·적응으로 가치 생성
- Sprint는 1개월 이하의 고정 길이 Event이며 Planning·Daily Scrum·Review·Retrospective 포함
- Increment는 이전 결과와 통합되고 DoD를 충족한 사용 가능한 제품의 진전
- Increment는 Sprint 중에도 전달 가능
- Scrum은 Agile과 같은 말이 아니며 Jira Board를 쓴다고 자동으로 Scrum이 되지 않음
- 이번 10일 계획은 교육용 적용안

##### Scrum Team · 세 가지 Accountability

- Accountability는 직급·직책이 아니라 결과에 대한 책임의 방향
- Product Owner는 제품 가치·Product Goal·Backlog 관리, 우선순위 결정
- Scrum Master는 Scrum 정착과 팀 효과성 지원, 협업 방해요인 제거
- Developers는 계획·Increment 제작·DoD 준수
- 4인 팀에서는 한 사람이 두 책임을 겸할 수 있음
- 가치 우선순위 결정자·팀 운영 지원자·결과 제작자는 구분
- 기술 직무 분류와 Scrum 책임은 별개

##### Scrum Events · 회의의 목적을 구분한다

- Sprint Planning은 목표·선택 업무·수행 방법 계획
- Daily Scrum은 Developers의 Sprint Goal 진척 검사와 계획 조정, 15분 Event
- Sprint Review는 결과와 환경 변화 검토, 작동하는 Agent 시연과 피드백
- Sprint Retrospective는 협업·테스트·병목 등 품질과 효과성 개선 계획
- Daily Scrum은 강사에게 보고하는 회의가 아님
- Review는 단순 승인 관문이나 발표회가 아님

##### Scrum Artifacts와 Commitments

- Product Backlog의 Commitment는 Product Goal
- Sprint Backlog의 Commitment는 Sprint Goal
- Increment의 Commitment는 Definition of Done
- Acceptance Criteria는 개별 Story의 구체적 성공 조건
- DoD는 계약·테스트·리뷰·실행 문서·비밀정보 검사 등 공통 품질 기준
- Story 완료 조건과 제품 공통 완료 기준을 함께 확인

#### Kanban

##### Kanban · 일을 시작하는 것보다 끝내는 것

- Kanban은 업무 흐름을 정의·시각화하고 진행 중 작업을 제어해 흐름을 개선하는 전략
- WIP는 시작했지만 완료되지 않은 업무
- WIP 제한으로 검토·통합 병목을 드러내고 기존 업무 완료에 집중
- 교육용 WIP 한도는 In Progress + Review 합계 3건
- Review에서 정체되면 새 업무보다 검토를 먼저 지원
- Kanban은 단순 상태 컬럼이 아니라 시작·완료 정의와 흐름·병목 개선

#### 팀 프로젝트 적용

##### 10일 프로젝트에서의 Scrum/Kanban 활용

- Scrum은 Sprint·책임·Event·Artifact를 갖는 프레임워크, Kanban은 흐름·WIP 제어 중심 전략, 함께 적용 가능
- 예시는 12/4~10 Sprint 1 Agent MVP, 12/10 Review·Retro, 12/11~17 Sprint 2 통합·품질·배포, 12/17 최종 시연·회고
- 매일 Daily Scrum과 Board 갱신
- 주기적으로 Review·실패 분석·우선순위 조정
- 완료 시 DoD·PR·실제 테스트 확인
- 정식 Scrum 적용 여부는 팀이 정하고 날짜별 필수 교육 목표와 충돌하지 않게 운영
- 날짜가 지났다는 이유로 검증하지 않은 업무를 Done 처리하지 않음

**핵심:** Scrum은 목표·책임·완료 기준을, Kanban은 진행 중 업무와 병목을 관리하며 Done은 검증으로 판단

### 7교시 · AI 프로젝트 5대 직무 & 4인 팀

#### 5가지 직무 개요

##### AI 프로젝트의 5가지 주요 직무 · 책임과 협업

- 직무는 사람이 아니라 수행할 업무와 산출물의 기준
- PM은 범위와 완료 시점, 산출물은 개발계획·Backlog·위험·의사결정
- 기획자는 누구의 어떤 문제를 풀지, 산출물은 User Story·SRS·업무/화면 흐름·AC
- Data Engineer는 데이터 제공 방식, 산출물은 수집·정제 Pipeline·Schema·데이터 기록
- AI Engineer는 모델·검색 정확도, 산출물은 RAG/모델·추론 함수·평가 결과
- Agent Engineer는 서비스 연결, 산출물은 Agent·Tool·API·UI·통합 테스트
- 권장 4인 구성은 A=PM+기획, B=Data, C=AI, D=Agent
- Infra/MLOps·QA는 공통 책임이며 담당 지정
- PM·기획자도 AI 기능 구현 또는 기술 검증에 참여

#### PM과 기획자

##### PM · 프로젝트 목표를 실제 결과로 만드는 역할

- PM은 Project Manager, 코딩 지시 직책이 아니라 목표·범위·일정·위험·통합 관리 책임
- Scope는 Must/Should/Later 합의와 변경 영향 확인, MVP 범위·SRS·Change Log
- Schedule은 작업 분해·의존관계·담당·목표일 협의, WBS·Jira Board·Milestone
- Resource는 팀원 역량·부하와 GPU·LLM 비용·환경 접근 확인
- Risk/Issue는 대응 담당과 확인일 지정, Risk/Issue Log
- Communication은 진행·장애 공유와 결정 근거 기록
- Quality/Delivery는 실제 동작·AC·DoD·테스트 증거로 완료 판단
- 근거 없는 일정 강요, 모든 PR 단독 승인, 진행률 임의 판단, 품질 미달 Done 처리는 금지
- 기술 결정은 담당 Engineer와 협의
- PM은 Product Owner·Scrum Master·PL과 같은 개념이 아님

##### PM의 하루와 의사결정 · 실제 상황에서 무엇을 할까?

- 업무 시작 시 목표·Jira·Blocker 확인
- 개발 중 지원·계약·변경 조율
- 통합 시 PR·실행·검증 증거 확인
- 마무리에 결정 기록과 다음 목표 정리
- 12/4 착수는 사용자 문제·역할·데이터 권한·범위, 증거는 개발계획·4인 담당·Backlog
- 12/7~9는 계약·샘플·모듈별 테스트·초기 통합
- 12/10~11은 MVP와 API/UI 통합, 실제 RAG+업무 Tool 실행
- 12/14~16은 평가·품질·실행 환경·배포 준비, STR·회귀·README
- 12/17은 데모·개인 기여·미완료 범위·회고
- PM도 평가 질문 작성·API 응답 대조·작은 검증 코드 등 실제 기술 과제 담당
- Daily Scrum은 PM에 대한 일방 보고가 아님

##### 기획자 · 사용자 문제를 개발 가능한 요구사항으로

- AS-IS는 현재 업무 방식과 문제, TO-BE는 개선한 목표 업무 방식
- 두 상태의 차이에서 요구사항 도출
- 사용자 문제 → 업무 시나리오 → 요구사항 → Acceptance Criteria 순서
- User Story 예시는 연구원으로서 보고서 내용과 인덱싱 상태를 한 번에 확인
- 화면/업무 흐름은 질문 → Loading → 답변·Sources·Tool 결과 → 실패/복구
- AC는 실제 ID·상태·출처 대조, 데이터 없음·복합 실패 시 완료 처리 금지
- 기획자는 무엇을 왜 만들지, PM은 어떻게 완성할지 담당
- 4인 팀에서 겸임해도 요구사항과 관리 책임 모두 수행

#### 기술 직무

##### Data Engineer · 사용할 수 있는 데이터의 제공 책임

- 수집한 원본을 AI·SQL Tool이 재현 가능하게 쓸 수 있는 형태로 제공
- Data Pipeline은 수집·변환·적재 흐름
- Data Contract는 필드·타입·단위·ID·누락·버전 규칙에 대한 합의
- Acquisition은 사용 허용 보고서와 가상 상태 데이터 확보
- Preprocessing은 PDF/Text 정제와 누락·중복·ID 검사
- Data Modeling은 보고서·상태·출처 관계 설계, `schema.sql`·ERD
- Loading/Quality는 DB 등록·샘플 조회·갱신 버전 검증
- Handoff는 AI/Agent 담당에게 정제 데이터와 조회 계약 전달
- Embedding/Index 구축은 AI Engineer와 합의, DB 접근 권한은 Agent 담당과 협의
- 데이터 수집 상세 실습은 2학기

##### AI Engineer · 모델·검색·분석 기능의 품질

- LLM·ML/DL·Vision·RAG 중 업무에 필요한 AI 기능을 선정·구현·평가
- 모든 주제에 모델 학습이 필요하지 않음
- RAG/LLM은 정제 Corpus → Embedding/Index → Retrieval → Reranking → Context → 생성·근거 평가
- ML/DL/Vision은 필요할 때 Dataset → 전처리 → 학습/사전학습 모델 → 독립 평가 → 추론 함수
- Inference Contract는 입력·출력·전처리·오류 조건을 정의한 함수·API 계약
- Evaluation은 Gold 질문과 검색·답변 결과 비교, 실패 분석
- AI 기능을 독립 검증한 뒤 Agent Engineer가 쓸 계약으로 제공
- 유창한 답변만으로 품질 판단하지 않음

##### Agent Engineer · 업무 Tool과 서비스를 통합하는 책임

- AI Engineer의 검색·추론 기능과 Data Engineer의 데이터를 실제 사용자 업무로 연결
- Orchestration은 여러 Tool·모델·서비스의 호출 순서·조건·실패 처리·상태를 조율하는 실행 제어
- Browser/API → Agent → Tools → Validator → Response/UI 흐름
- Architecture는 SDS·Sequence Diagram
- Tool Calling은 RAG 검색·상태 조회 등록과 인수·범위 검사
- Service Integration은 FastAPI·PostgreSQL 연결과 AI 생성 UI 검토
- E2E/Reliability는 실제 Tool 결과·출처·HTTP/업무 상태·비용 확인
- 모든 AI 모델을 혼자 만들지 않고 모델·데이터 담당과 계약 합의

#### 팀 구성

##### 4인 팀 업무 분담 · 주 담당과 공동 책임

- 권장안은 PM·기획 겸임과 Data·AI·Agent 담당 각 1명
- A → B/C/D는 SRS·User Story·AC·우선순위 전달
- B → C/D는 Data Contract와 샘플 전달
- C → D는 Model/Tool Contract 전달
- D → 전원은 API Contract와 실제 E2E 결과 전달
- 전원 → A는 Jira/PR 링크·평가 증거·이슈 전달
- 담당 지정은 혼자 해결하라는 의미가 아님, API/Tool 계약은 공동 합의하고 업무별 Reviewer 지정
- QA·Infra·배포를 한 사람에게 몰지 않음
- 대안 PM+Data는 데이터 범위가 작고 PM에게 기술 여력이 있을 때만 적용

**핵심:** 직무는 산출물과 계약의 기준이며 주 담당과 Reviewer를 두되 결과는 팀 공동 책임

### 8교시 · AI Data Acquisition · 핵심

#### 데이터 종류와 수집

##### AI 데이터의 종류 · 무엇을 확보해야 하는가?

- 자체 모델을 학습하지 않는 Agent도 RAG Corpus·업무 데이터·평가 데이터가 필요할 수 있음
- Training/Validation/Test는 추가 분류·예측 모델을 개발할 때 필요
- RAG Corpus는 허용 보고서·매뉴얼·정책 문서 등 검색 근거
- Business Data는 보고서 ID·등록·인덱싱 상태 DB 등 업무 Tool의 조회·계산 대상
- Evaluation Data는 질문·Gold ID·예상 Tool·기대 결과
- Embedding/Index 생성은 LLM 가중치 학습과 다름
- 데이터 수집 상세 실습은 2학기

##### Data Acquisition · 대표적인 데이터 수집 방법

- Data Acquisition은 적법한 경로로 원본을 확보하고 출처·이용조건·형식·품질을 확인하는 활동
- Dataset Download는 공개·허용 파일 확보
- Open API는 정해진 요청·응답 규격으로 조회
- Crawling/Scraping은 허용된 페이지 탐색과 항목 추출
- Document Parsing/OCR은 문서 본문·표·스캔 문자 추출
- DB Extraction은 허용된 DB 조회와 Export
- Synthetic Data/Labeling은 가상 업무 데이터나 정답·Annotation 작성
- 문제 정의 → 후보 탐색·권한 확인 → 샘플 수집 → 정제·저장 순서
- 데이터 플랫폼 안내서는 별도 배포 자료이며 승인·비용·라이선스·실제 파일은 팀이 직접 확인
- 무단 Crawling·인증 우회·개인정보·기밀 원문 수집 금지

#### 데이터 선정

##### 데이터 선정 · 착수 전 최소 확인 기준

- 데이터가 없거나 이용 권한·평가 기준이 확인되지 않으면 주제 타당성이 낮음
- 많은 양보다 실제 사용할 수 있는 작은 샘플 우선
- Access/License는 원본 URL·이용조건·승인·비용 확인
- Sample/Quality는 파일을 열어 ID·필드·단위·Label·누락·중복 확인
- Evaluation은 독립 평가 질문·정답·근거·기대 Tool 정의 가능 여부
- Reproducibility는 원본·정제본·수집일·버전·정제 규칙 기록
- Fallback은 접근 불가 시 대체 자료 또는 범위 축소
- Evaluation Data를 보며 계속 튜닝하면 독립 평가가 아님
- 가상 데이터는 가상임을 명시
- PM·기획자와 Data Engineer가 확보 가능성 확인, AI·Agent Engineer가 활용 가능성 검증

**핵심:** 공개 여부와 이용 허락을 구분하고 권한·샘플·평가 기준이 확인된 작은 데이터부터 확보

### 9교시 · Jira & Backlog

#### Jira 구조와 업무 정의

##### Jira · 일정표보다 먼저 업무의 구조를 만든다

- Jira는 업무별 담당·우선순위·상태·기한·관계를 기록하는 Atlassian 업무 추적 도구
- Work item은 관리할 업무 한 건, Key는 `AGENT-12` 같은 고유 식별자
- 실제 Jira Cloud에서 Spaces → Create space → Scrum 템플릿 → Team-managed로 팀 Space 생성
- 관리자가 Atlassian Administration에서 팀원 초대와 Jira 접근 허용, Space settings → Access로 참여 확인
- Free 플랜은 역할·권한 편집에 제한
- 업무 유형은 Epic·Story·Task·Subtask·Bug
- 기본 계층은 Epic → Story/Task/Bug → Subtask, Story와 Task는 기본적으로 부모·자식이 아님
- 메뉴·필드·권한은 설정에 따라 다름
- 완료 기준과 작업 흐름 합의 없이는 Jira를 도입해도 일정 관리가 되지 않음

##### User Story · 사용자 가치와 완료 기준

- User Story는 사용자 역할·원하는 행동·이유를 표현한 요구사항
- Acceptance Criteria는 정상·예외 결과로 확인하는 구체적 조건
- Create (+)에서 Space·Work type 선택 후 Summary·Description(AC 포함) 작성
- 필드가 안 보이면 Full form 또는 Configure Fields에서 Parent·Assignee·Priority·Due date 확인
- 업무 상세에 담당·우선순위·기한 설정, PR URL은 설명·댓글에 기록
- 기술만 있고 사용자 문제와 성공 조건이 없는 Story는 나쁜 예
- AC는 실제 입출력으로 확인 가능해야 하며 기술 작업은 Task로 분리 가능

#### 계획과 일정

##### Backlog와 Board · 계획과 실제 작업을 연결

- Backlog는 앞으로 할 일의 우선순위 목록
- Board는 현재 작업 상태의 시각화
- Workflow는 상태와 허용 전환 규칙
- Backlog에서 업무 생성·드래그로 우선순위 조정·Sprint 배치
- Create sprint 후 이름·목표·기간 합의, 연습용 시작 또는 12/4 실제 시작을 위해 계획 상태 유지
- Board에서 To Do → In Progress → In Review(설정 시) → Done 이동
- 검토와 완료 조건 충족 시에만 Done
- 로컬 Jira 모형은 실제 Jira 계정과 동기화되지 않는 보조 실습용 Web App

##### 일정관리 · 의존관계와 추정의 차이

- Dependency는 한 작업이 다른 작업 결과에 의존하는 관계
- Story Point는 팀이 합의한 상대적 규모 추정치이며 시간과 1:1 변환하지 않음
- WBS는 범위를 계층적으로 분해한 구조, Gantt Chart는 기간을 시간축에 표시한 차트
- Timeline에서 Epic·업무 계획 기간 확인
- Linked work items에서 blocks / is blocked by 지정, 지원 범위는 설정별 차이
- 선행 작업을 고려해 일정 조정, 막힌 이유와 해결 주체 기록

#### GitHub 연결

##### Jira ↔ GitHub · 요구사항부터 코드와 테스트까지

- Traceability는 요구사항 → 업무 Key → 변경 코드 → 테스트 결과의 연결
- 업무 Key를 Branch·Commit·PR 제목에 포함
- Done은 업무 AC와 공통 DoD 충족 시점
- PR 병합만으로 업무 완료가 보장되지 않음
- 자동 연결은 별도 Integration·권한·설정 필요
- 연동되지 않은 환경에서는 Issue·PR URL을 서로 기록

#### 실습

##### Jira 업무 등록 및 협업 수행 예시

- 팀 25분, 실제 Jira Cloud에서 Free 사이트 가입 → Scrum Space → 팀원 초대 → Epic별 업무 등록
- Epic 4개와 하위 Story/Task 등록 후 Parent 지정
- Assignee·Priority·Due date·Linked work items 입력
- Backlog에서 Sprint 생성·업무 배치, 연습용 시작 또는 12/4 계획 유지
- Board에서 상태 변경, 업무 상세에 PR URL·테스트 근거 기록
- AC/DoD를 충족한 경우만 Done
- Summary 탭은 상태별 업무·담당자별 부하 확인용, 업무 건수와 실제 공수·품질은 구분
- 접근이 어려우면 로컬 Jira 실습 모형으로 같은 개념 연습, 유료 기능·권한 강제 없음

**핵심:** Jira는 업무 구조와 흐름을 관리하고 완료는 PR·테스트 증거와 AC·DoD 충족으로 판단

### 10교시 · Project Management

#### 범위와 위험

##### Scope & MVP · 작은 서비스부터 완성한다

- Scope는 포함·제외 범위, MVP는 핵심 사용자 가치를 검증할 최소 범위
- MVP는 기술 개수의 최소화가 아님
- Must는 단일 Agent·2개 이상 실제 Tool·RAG, FastAPI·PostgreSQL·간단한 UI, 평가·회귀·협업 증거
- Later는 Multi-Agent·MCP·LangGraph 직접 구현, 복잡한 UI·권한 포털·실시간 스트리밍, 대규모 성능 튜닝·상용 운영
- 작은 실제 업무를 성공시킨 뒤 확장

##### Risk Management · 위험을 미리 발견하고 대응

- Risk는 아직 일어나지 않은 불확실성, Issue는 이미 발생한 문제
- 데이터 확보 실패는 샘플 다운로드 불가가 신호, 대체 공개·가상 데이터나 범위 축소로 대응
- RAG 품질 미달은 Gold 근거 검색 실패가 신호, 파싱·검색·생성 분리 개선으로 대응
- 통합 지연은 계약 없는 독립 개발이 신호, 초기 수직 흐름과 Fixture로 대응
- GPU/API 예산은 메모리 부족·비용 급증이 신호, 작은 모델·샘플·호출 제한으로 대응
- 위험마다 담당·확인 시점·대응 기록
- 위험 점수는 교육용 상대 판단이며 실제 확률이 아님

#### 일정

##### 10일 일정 · 일자별 핵심 산출물과 의존관계

- 커리큘럼 12/4~17의 지정 순서는 기준점이며 독립 작업은 병행 가능
- 작업마다 실제 완료 조건 존재
- 12/16 Docker는 별도 교육 일정
- 마지막 날 처음 통합하지 않고 12/10 이전에도 작은 실제 흐름 실행

#### 품질과 통합

##### Quality & Evaluation · Agent 품질은 한 가지 점수가 아니다

- Tool Selection은 필요한 Tool의 실제 실행 여부, 기대 호출과 검증된 Trace 비교
- Retrieval은 Gold 근거의 후보 포함 여부, Recall@k·순위
- Generation은 답변과 근거의 일치, Faithfulness·사람 검토
- API/UI는 오류·상태 계약 준수, 정상·실패 Fixture와 Live E2E
- 운영은 재현·비용·Latency, 버전·호출 수·측정 범위
- LLM Judge 점수는 보조 수단이며 정답 근거·사람 평가와 대조
- 업무 성공률과 실패 유형을 함께 보고 평가 결과를 Backlog로 되돌림

##### Communication & Integration · 매일 작은 결과를 통합

- Integration은 독립 개발 기능을 연결해 전체 서비스를 만드는 과정
- Regression Test는 변경 후 기존 기능이 깨지지 않았는지 검사
- 계약 → 병렬 개발 → 작은 PR → 회귀 검증 → Review 순환
- 통합 계약과 검토 없는 분업은 실패
- 오늘은 주제와 협업 방향 논의, 내일부터 계약·Backlog·PR·테스트 증거 기록

**핵심:** 작은 수직 흐름을 먼저 완성하고 진척은 Jira 상태가 아니라 실제 테스트와 재현 증거로 판단

### 11교시 · Project Topic & MVP

#### 필수 범위와 평가 기준

##### 1차 팀 프로젝트 · 자유 주제와 공통 필수 범위

- 제시된 주제가 아니어도 문제와 데이터가 확보되면 새 주제 가능
- 공통 핵심은 단일 Agent·실제 Tool 2개 이상·RAG·FastAPI
- PostgreSQL/pgvector 기반 검색과 업무 조회
- 근거·실제 Tool 실행·오류 및 평가·협업 포함
- 전원 Agent 기능 참여와 GitHub PR·협업 규칙
- 팀별 선택은 업무 분야·사용자·Tool 구성과 Data 분석·Vision·ML/DL 추론 연동
- UI는 AI Tool로 생성 가능
- MCP·Multi-Agent·LangGraph 직접 구현은 이후 범위

##### 프로젝트 주제 평가 기준 · 세 관점은 독립적

- 구현 난이도는 Basic 기존 RAG/SQL/API 응용, Intermediate 분석·OCR·복수 기능, Advanced 검증된 ML/DL 추론 추가
- 현업 범용성은 ★ 특정 제한 업무부터 ★★★ 여러 산업 재사용까지
- 현업 특수성은 ★ 일반 업무 이해부터 ★★★ 전문 데이터·검증 필요까지
- 범용성과 특수성은 반대 척도가 아님
- 같은 주제도 범위·데이터·평가 조건에 따라 난이도가 달라짐
- 별점과 난이도는 시장 통계나 취업 보장 지표가 아닌 교육용 비교 예시
- 높은 난이도·별점보다 완성도·사용 가치·검증 가능성 우선

#### 난이도별 주제 후보

##### Basic · 기존 기술로 완성 가능한 업무형 Agent

- 새 모델 학습보다 사용자 업무·문서·DB·Tool과 실행 품질에 집중
- 후보는 보고서 분석·고객 상담·사내 업무지원·회의록 분석·논문 검색·제품 매뉴얼·채용공고 분석·공공정책 안내 Agent 8개
- 주요 기술 키워드는 RAG·pgvector·SQL·Metadata Filtering·Structured Output
- Basic은 단순하거나 가치가 낮다는 뜻이 아니며 범위가 명확하면 높은 완성도 가능

##### Intermediate · 분석 및 복수 데이터 통합

- RAG·SQL에 정형 데이터 분석·OCR 등 추가 기능을 연결
- 후보는 금융 분석·재무제표 분석·제조 설비 유지보수·물류 재고관리·IT 장애 대응·계약서 검토 보조·보안 로그 분석·이미지·문서 통합 검색 Agent 8개
- 주요 기술 키워드는 Pandas·Statistics·Log Parsing·Document Parsing·OCR·VLM
- 분석 수치는 LLM 추정이 아니라 검증된 Python/SQL Tool 계산 결과 사용

##### Advanced · AI 모델 추론을 Agent Tool로 연결

- 학습 또는 사전학습 모델을 적용하고 독립 검증 후 Agent에 연결
- 후보는 금융 예측·제조 불량 탐지·심혈관 영상 분석 보조·설비 고장 예측·물류 수요 예측·건설 도면 분석·위성영상 분석·네트워크 이상탐지 Agent 8개
- 주요 기술 키워드는 Regression·LSTM·Time Series·CNN·YOLO·Segmentation·Anomaly Detection
- 모델 입력·출력 계약과 실패 처리, 독립 평가가 핵심
- 데이터·모델·검증 조건이 없으면 Basic 또는 Intermediate MVP로 축소
- 의료·금융은 교육·분석 보조 범위만 다룸

##### AI Agent Project Explorer · 관심 조건으로 탐색

- 난이도·범용성·특수성·산업 분야를 조합해 24개 후보의 업무·Tool·데이터·MVP 확인
- 24개는 참고 예시이며 실제 데이터 접근이나 시장 수요를 보장하지 않음
- 새로운 주제도 같은 기준으로 검토

#### 난이도 조정과 Tool 설계

##### 난이도별 Architecture · 기능이 어디에 추가되는가?

- 기존 서비스 구조를 유지하면서 업무 Tool을 확장
- Advanced에서도 모델 학습이 필수는 아니며 검증된 사전학습 모델 추론 재사용 가능

##### 동일 주제에서 난이도를 조정하는 방법

- 분야가 아니라 기능·모델·데이터·평가의 범위로 난이도 조절
- 금융은 문서 검색 → 재무·수치 분석 → 시계열 예측
- 제조는 설비 매뉴얼 검색 → 센서·이력 분석 → 불량 탐지·고장 예측
- 의료·물류·연구개발·IT 운영도 검색·안내 → 분석·집계 → 예측·탐지 모델 순으로 확장
- 모든 단계는 공통 Agent·Tool·RAG·API MVP 유지
- Basic 수직 흐름을 완성한 뒤 단계적으로 확장

##### 현업 예시 · 금융·Vision·제조 Agent의 Tool 설계

- 도메인 기술을 별도 함수·모델로 검증한 뒤 Tool로 제공
- 금융 예측은 투자 조언이 아님
- Vision 의료 예시는 교육용 분석 보조
- 실제 서비스의 전문 검증·권한은 별도

#### 주제 확정

##### 주제 타당성 · 10일 내 데이터와 MVP를 확보할 수 있는가?

- 세 분류 지표는 주제 비교 기준이며 착수 여부는 데이터·권한·성공 기준·일정으로 결정
- 이용 권한·샘플·평가 가능성·10일 범위 중 미확인 조건이 있으면 점수가 높아도 확정하지 않음

##### 주제 선정과 포트폴리오 · 기술보다 검증 가능한 가치

- 관심 직무와 연결하되 특정 분야·난이도를 강제하지 않음
- PM/기획자는 사용자 문제·요구사항·일정/위험·평가와 개인 기술 기여 강조
- AI Agent Engineer는 Tool 실행·RAG·업무 성공·오류 대응 강조
- AI Core Engineer는 모델·검색 평가와 추론 계약 강조
- Vision Engineer는 이미지 전처리·정확한 출력·평가 강조
- Data Engineer/Analyst는 정제 Pipeline·EDA·품질·데이터 계약 강조
- Backend Engineer는 API/DB·예외·권한 경계·통합 강조
- AI Infra/MLOps는 환경 재현성·자원·Latency·배포 강조
- 실습 04는 팀 20분, 가상 프로젝트로 요구사항에서 WBS까지 미니 설계
- 문제·선택 이유·실제 동작·실패 분석·개인 기여를 설명할 수 있는 결과물이 중요

**핵심:** 주제는 별점보다 데이터 권한·샘플·평가 가능성과 10일 MVP 범위로 확정

### 12교시 · Team Kick-off Meeting

#### 킥오프 진행

##### 12교시 · Team Kick-off Meeting (50분)

- 17:30~18:20 팀별 자율 대화
- Kick-off Meeting은 구성원이 목표·역할·협업 방식·관심사를 공유하는 첫 회의
- 주제 확정·산출물 작성·제출·공식 발표·채점 없음
- 권장 흐름은 서로 이해하기 → 관심 주제와 서비스 → 역할 → 협업 방식 → 다음 날 준비
- 시간 배분과 순서는 권장 예시이며 팀마다 유연하게 운영

##### Kick-off Meeting · 자유롭게 이야기할 주제

- 팀원이 직접 대화를 이끄는 시간, 질문은 참고용
- 기술과 관심은 자신 있는 기술과 더 해보고 싶은 기술
- 사용자와 프로젝트는 해결하고 싶은 문제와 실제 사용 화면
- 역할과 협업은 맡고 싶은 일과 막혔을 때 돕는 방식
- 개발 환경과 준비는 GitHub·Jira·데이터 접근 문제와 내일 확인할 부분
- 정답·필수 합의·기록 양식·제출 없음

#### 다음 날 안내

##### 12월 4일 · 1차 팀 프로젝트 착수 안내

- 내일 확인할 영역은 프로젝트·팀 역할·협업·설계·검증
- 프로젝트는 사용자 문제·후보 주제·데이터 사용 가능성
- 팀 역할은 PM/기획·Data·AI·Agent 담당과 공동 책임
- 협업은 GitHub Repository·PR·Jira Backlog 접근
- 설계는 핵심 사용자 시나리오·MVP·API/Tool 계약
- 검증은 작은 실제 흐름부터 실행·평가
- 구체적인 계획과 개발은 프로젝트 기간에 진행

**핵심:** 오늘은 부담 없이 팀의 관심과 협업 방향을 나누고 구체적 계획·개발은 12/4 착수부터 진행
