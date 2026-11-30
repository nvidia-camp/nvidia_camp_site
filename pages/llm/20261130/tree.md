# Day31 강의구조와 핵심설명 · FastAPI & LangChain Integration

- 원자료: `Day31_20261130.html` · 2026.11.30 (월) · Day 31 · 생성형 AI·LLM 및 RAG 엔지니어링
- 범위: 표지·목차 2개, 8교시 51개 화면. 총 53개 화면
- 교시는 HTML의 Chapter 01~08에 대응하며 교시 제목은 `chapters[].name` 원문 표기
- 교시 아래 학습 주제와 ‘도입’ 묶음은 정리를 위해 붙인 편집 표현. 화면 제목은 원문 유지

## 강의 목차

```text
FastAPI & LangChain Integration
├─ 도입
│  ├─ FastAPI & LangChain Integration
│  └─ 목차
├─ 1교시 · System Architecture
│  ├─ 서비스 전체 구조와 3일 일정
│  │  ├─ 전체 지도 · FastAPI와 LangChain은 어디에서 연결될까요?
│  │  └─ 3일간 하나의 AI Agent 서비스를 완성합니다
│  ├─ Layer 설계와 구현 순서
│  │  ├─ Layer를 나누는 이유는 무엇일까요?
│  │  ├─ Layer의 책임을 공간으로 나누어 봅니다
│  │  └─ 프로젝트를 어떤 순서로 구현해야 할까요?
│  └─ 실습
│     └─ 실습 01 안내 · 프로젝트 구조와 환경 확인
├─ 2교시 · FastAPI & API Contract
│  ├─ FastAPI의 역할과 요청 처리 흐름
│  │  ├─ FastAPI와 LangChain의 역할은 서로 다릅니다
│  │  └─ HTTP Request가 Python 함수로 연결되는 과정
│  ├─ Request·Response Schema
│  │  ├─ Pydantic · Request Schema에서 입력을 먼저 제한합니다
│  │  └─ Response Schema · 업무 상태와 HTTP 상태를 구분합니다
│  ├─ Router 등록
│  │  └─ APIRouter · Endpoint를 만들고 Application에 등록합니다
│  └─ 실습
│     └─ 실습 02 안내 · 최소 API 및 Schema 검증
├─ 3교시 · Configuration & Runtime
│  ├─ 설정과 의존 객체 구성
│  │  ├─ Settings · 서버 설정은 어디에서 관리하나요?
│  │  └─ Runtime · 여러 모듈에 필요한 객체를 한 곳에서 구성합니다
│  ├─ 객체 수명과 로딩 시점
│  │  ├─ Application Scope와 Request Scope를 구분합니다
│  │  ├─ Lazy Loading · GPU 모델은 필요한 시점에 한 번 로드합니다
│  │  └─ create_app() · app.state · Lifespan의 연결
│  └─ 실습
│     └─ 실습 03 안내 · 환경설정 및 Runtime 연결
├─ 4교시 · Repository & Retriever
│  ├─ 기존 DB와 데이터 접근 계층
│  │  ├─ 기존 6종 보고서 DB를 그대로 사용합니다
│  │  ├─ Repository Pattern · SQL을 한 곳에서 관리합니다
│  │  ├─ Connection Pool과 Read-only Transaction
│  │  └─ Connection은 어떻게 대여되고 반환될까요?
│  ├─ Vector 검색과 Document 변환
│  │  ├─ 질문은 어떻게 Vector가 되고 후보 보고서가 될까요?
│  │  ├─ CUDA E5와 pgvector는 어떻게 연결되나요?
│  │  └─ SQL Row를 LangChain Document로 변환합니다
│  └─ 실습
│     └─ 실습 04 안내 · 실제 GPU와 DB 검색 연동
├─ 5교시 · Reranking & Context
│  ├─ Reranker의 역할과 호출 코드
│  │  ├─ Retriever와 Reranker의 책임은 서로 다릅니다
│  │  └─ 실제 CUDA Cross-Encoder 호출 코드를 읽습니다
│  ├─ k 예산과 Context 구성
│  │  ├─ Candidate-k와 Context-k는 왜 별도로 관리할까요?
│  │  └─ Context Builder · 선택한 문서와 실제 출처를 함께 관리합니다
│  └─ 시연과 실습
│     ├─ 시연 · k와 Context 예산에 따라 실제 포함 ID가 달라집니다
│     └─ 실습 05 안내 · Reranker와 Context Builder 연결
├─ 6교시 · LangChain RAG Pipeline
│  ├─ LangChain의 위치와 단계 분리
│  │  ├─ LangChain은 RAG Service의 어느 위치에 사용되나요?
│  │  └─ Retrieve·Context 준비와 Generation을 분리합니다
│  ├─ Prompt와 LCEL Chain 실행
│  │  ├─ ChatPromptTemplate · 질문과 근거를 Message로 구성합니다
│  │  └─ LCEL Chain 선언과 실제 LLM API 호출은 언제 일어나나요?
│  ├─ 모델 출력 검증
│  │  └─ AIMessage를 검증된 서비스 결과로 변환합니다
│  └─ 실습
│     └─ 실습 06 안내 · 실제 LLM API 기반 RAG Pipeline
├─ 7교시 · Backend Service Integration
│  ├─ Service Layer와 Runtime 조립
│  │  ├─ Service Layer · 같은 업무 기능을 API와 Tool에서 재사용합니다
│  │  ├─ Runtime에서 RagService와 RagPipeline을 조립합니다
│  │  └─ Endpoint가 Service를 호출하면 어떤 값이 반환되나요?
│  ├─ 전체 실행 흐름과 실행 기록
│  │  ├─ VS Code · 전체 프로젝트의 파일과 실행 흐름
│  │  └─ Request ID · Latency · Execution Trace를 왜 기록할까요?
│  └─ 실습
│     └─ 실습 07 안내 · FastAPI 기반 LangChain RAG 서비스 완성
└─ 8교시 · API Testing & Debugging
   ├─ 서버 실행과 API 호출
   │  ├─ Uvicorn 실행 · Swagger UI로 실제 API를 확인합니다
   │  └─ Postman · API Request와 Response를 직접 확인합니다
   ├─ 응답 확인과 오류 구분
   │  ├─ 정상 응답에서 무엇을 확인해야 할까요?
   │  ├─ DB·CUDA·LLM 오류를 어떻게 구분할까요?
   │  └─ 근거 부족과 출력 검증 실패는 다르게 처리합니다
   ├─ 다음 수업 연결
   │  └─ 내일의 5개 Tool은 오늘 만든 기능을 어디에서 사용할까요?
   └─ 실습
      └─ 실습 08 안내 · 전체 서비스 통합 검증
```

## 핵심 설명

### 도입

##### FastAPI & LangChain Integration

- FastAPI API에서 기존 LangChain RAG를 호출하는 Direct RAG 서비스를 다루는 Day31 표지

##### 목차

- System Architecture → API 계약 → Runtime → 검색 → Reranking·Context → LangChain Pipeline → Service 통합 → API 검증 순서의 8개 Chapter 구성

### 1교시 · System Architecture

#### 서비스 전체 구조와 3일 일정

##### 전체 지도 · FastAPI와 LangChain은 어디에서 연결될까요?

- 기존 AI 서비스 전체 구조는 그대로 유지
- 오늘 연결하는 경로는 Agent가 아닌 API → RAG Service → 검증된 응답
- 기존 RAG를 API에서 독립적으로 호출하는 구조
- 내일 Agent의 `rag_search`도 같은 Service 사용 가능
- 전체 지도는 논리 구조이며 DB와 LLM은 외부 연계

##### 3일간 하나의 AI Agent 서비스를 완성합니다

- 11/30 Day31은 Agent 없이 검색·생성·검증을 수행하는 FastAPI 기반 Direct RAG
- 12/01 Day32는 기존 Service·Repository를 재사용하는 단일 Agent와 5개 Tool
- 12/02 Day33은 Fetch API로 요청·답변·출처·Trace를 연결하는 Frontend·Backend 통합
- 오늘 만든 Backend가 이후 Agent와 Frontend의 기반
- Agent 직접 구현·LangGraph·MCP·Frontend 구현은 오늘 범위 밖
- 1차 팀 프로젝트는 12월 4일 시작
- 새로운 Framework보다 기존 기술을 스스로 연결하는 능력을 우선

#### Layer 설계와 구현 순서

##### Layer를 나누는 이유는 무엇일까요?

- HTTP·업무 로직·DB 접근·모델 추론을 한 함수에 몰아넣으면 수정·재사용·테스트가 어려움
- API(`api/`)는 HTTP Request/Response와 Schema 검증 담당, Postman·Frontend와의 계약 유지
- Service(`services/`)는 업무 메서드 실행·결과 매핑·Request ID 담당, API와 내일의 Tool이 같은 기능 호출
- Data Access(`db/`)는 고정 SQL·Connection·Transaction 담당, DB 스키마·조회 변경의 영향 범위 제한
- AI(`rag/`)는 Embedding·Retrieve·Rerank·Context·생성 담당, 모델·검색 모듈 단위 검증 가능
- Core(`core/`)는 Settings·Runtime·Model Factory 담당, 공통 의존 객체의 생성과 수명 관리
- 호출 방향은 API → Service → RAG → Repository·Model
- Layer 구조는 FastAPI가 강제하는 규칙이 아닌 유지보수와 검증을 위한 설계 선택

##### Layer의 책임을 공간으로 나누어 봅니다

- 요청·업무·AI·데이터 접근·공통 설정의 책임을 분리해 유지보수와 테스트 용이
- Core는 요청마다 통과하는 순차 처리 단계가 아닌 공통 객체 구성·관리 영역
- PostgreSQL과 LLM API는 FastAPI Application 밖의 외부 연계
- Service는 동일한 업무 기능을 API와 이후 Tool에서 재사용

##### 프로젝트를 어떤 순서로 구현해야 할까요?

- 폴더를 먼저 설계한 뒤 의존 관계를 따라 작은 기능부터 확인
- 구현 순서는 환경·Schema → DB·GPU → RAG → Service → API → 테스트
- 구현 순서와 요청 실행 순서는 서로 다름
- Day30 코드의 DB·GPU·RAG·공통 Schema는 재사용
- 신규 구성은 `RagAskRequest`·`RagAskResponse`·`RagService`·Router와 Runtime 연결

#### 실습

##### 실습 01 안내 · 프로젝트 구조와 환경 확인

- 준비물은 기존 CUDA venv, `report_agent_lab`, Day30 기반 코드, `.env.example`
- 실습 01~08은 하나의 `report-agent-service` 프로젝트에서 순서대로 진행하며 난이도는 하나만 선택
- 01_basic은 프로젝트를 열고 가상환경·DB·설정 경로 확인, 결과는 Python 실행 경로와 CUDA 확인
- 02_intermediate는 신규 파일과 재사용 파일 구분 및 import 관계 설명, 결과는 모듈 연결표
- 03_advanced는 의존성 점검과 DB 불변성 확인 계획 작성, 결과는 패키지 검사·DB 스냅샷 계획
- 남길 결과는 환경 점검 기록과 파일별 책임표
- 완료 기준은 새 DB 생성 없이 같은 프로젝트에서 다음 실습을 진행할 준비
- 기존 torch 강제 재설치와 API Key 출력 금지
- 이해 확인은 Agent보다 RAG API를 먼저 만드는 이유, Repository가 HTTP 응답을 직접 만들 때의 결합 문제

**핵심:** HTTP·업무·데이터·AI 책임을 Layer로 나누고 의존 관계 순서로 구현해야 오늘의 RAG Backend를 내일 Agent와 Frontend에서 재사용 가능

### 2교시 · FastAPI & API Contract

#### FastAPI의 역할과 요청 처리 흐름

##### FastAPI와 LangChain의 역할은 서로 다릅니다

- FastAPI는 Python Web API Framework, LangChain은 LLM 기반 애플리케이션 구성 Framework
- FastAPI는 HTTP 요청 수신, Pydantic 입력 검증, Endpoint에서 Service 호출, 응답 직렬화 담당
- LangChain은 Runnable·Prompt·Chat Model을 연결해 근거 기반 답변 생성
- Frontend·Postman·다른 Backend가 HTTP API를 호출하고 Service 안의 Python 코드가 LangChain 실행
- 오늘 실행 경로는 `POST /api/v1/rag/ask` → `RagService` → `RagPipeline.run()`
- Uvicorn은 HTTP 연결을 처리해 FastAPI Application을 실행하는 ASGI Server
- LangChain은 별도 HTTP Server나 GPU 추론 엔진이 아님
- HTTP와 AI 처리의 책임을 나누면 API를 유지한 채 RAG 내부 개선 가능

##### HTTP Request가 Python 함수로 연결되는 과정

- Method와 URL이 일치하는 Route 탐색 → Request Body 검증 → Endpoint 실행
- Route 등록은 서버 구성 시점, Endpoint 실행은 요청 수신 시점
- Request Body의 JSON·Schema 검증 실패 시 422 반환
- Runtime 생성과 Preflight는 Endpoint 안에 있으므로 422 요청에서는 DB·GPU·LLM 업무 미시작
- Route가 없으면 404, Method가 다르면 405 가능

#### Request·Response Schema

##### Pydantic · Request Schema에서 입력을 먼저 제한합니다

- 사용자가 보낼 수 있는 필드를 명확히 제한
- 서버의 모델·DB·검색 상한은 요청으로 변경 불가
- `question`은 공백 제거 후 5~300자
- Category는 기존 6개 코드 또는 `null`
- `extra='forbid'`·`strict=True`는 재사용 Contract에 정의
- 검증 결과는 `RagAskRequest` 또는 422
- `strict=True`는 불필요한 타입 변환 제한, `extra='forbid'`는 선언되지 않은 필드 거부
- FastAPI는 Pydantic 선언으로 OpenAPI JSON Schema를 생성해 `/docs`에 표시
- 입력 계약 검사이며 사용자 인증이나 자연어 의미 검증은 아님

##### Response Schema · 업무 상태와 HTTP 상태를 구분합니다

- 모델 원본 응답을 그대로 반환하지 않고 Service가 검증한 값을 Response Schema에 담음
- 응답 필드는 `request_id`·`status`·`answer`·`sources`·`latency_ms`
- `status`는 `completed` 또는 `insufficient_evidence`
- `sources`는 실제 인용한 Source 목록
- `latency_ms`는 Meter 생성부터 `summary()`까지의 경과 시간
- HTTP 200은 정상 HTTP 응답이라는 의미이며 근거 부족도 정상 처리 결과로 반환 가능
- `response_model=RagAskResponse`는 정상 응답의 구조·타입 검증, 직렬화, OpenAPI 문서화에 사용
- 반환값이 계약과 맞지 않으면 서버 오류 발생 가능
- Context Source ID와 Citation 일치는 RAG 코드가 별도 검사
- 답변 사실성은 원문 대조 등 별도 평가 대상
- 오류 응답은 별도 Exception Handler가 처리

#### Router 등록

##### APIRouter · Endpoint를 만들고 Application에 등록합니다

- Router는 API 경계를 담당하며 Runtime을 얻어 Service 호출
- SQL과 LLM Prompt는 Router에 직접 작성하지 않음
- 유효한 요청이 오면 `runtime.health()` → `runtime.rag_service.ask(body)` 실행
- `app/main.py`에서 `prefix=/api/v1`과 `/rag/ask`가 합쳐져 `POST /api/v1/rag/ask`
- 동기 DB·LLM 호출과 GPU 추론을 사용하므로 Endpoint는 일반 `def`로 선언
- FastAPI는 일반 `def` Endpoint를 Thread Pool에서 실행
- 동기 함수를 `async def` 안에서 직접 실행하면 Event Loop 차단 가능
- `async def`로 바꿔도 비동기 I/O나 GPU 병렬 추론이 자동으로 되지 않음
- Endpoint의 Thread Pool과 모델별 Lock은 서로 다른 장치

#### 실습

##### 실습 02 안내 · 최소 API 및 Schema 검증

- 준비물은 실습 01 프로젝트, Request·Response Schema, Router 예제
- 01_basic은 Router와 Request 필드를 완성하고 개발용 Stub으로 HTTP 경계 확인, 결과는 정상 200·잘못된 요청 422
- 02_intermediate는 Response Schema와 공통 오류 Envelope 연결, 결과는 응답 필드·타입 검사
- 03_advanced는 TestClient로 잘못된 JSON·추가 필드·Method·경로 검증, 결과는 HTTP 계약 테스트
- 남길 결과는 정상·잘못된 JSON 요청 결과와 경로 확인
- 완료 기준은 API URL과 Request Schema 설명, 정상·실패 구분
- 이 단계의 Stub은 HTTP 계약 검사용이며 실제 RAG 성공으로 기록하지 않음
- 이해 확인은 `include_router()`가 LLM을 호출하지 않는 이유, 공백만 있는 `question`의 422

**핵심:** 입력은 Request Schema에서 먼저 제한하고 출력은 Response Schema로 고정하며, HTTP 상태와 업무 상태를 구분해야 API 계약 유지 가능

### 3교시 · Configuration & Runtime

#### 설정과 의존 객체 구성

##### Settings · 서버 설정은 어디에서 관리하나요?

- 코드와 환경 설정을 분리하면 기존 DB·모델을 같은 코드로 재사용 가능
- `.env`는 서버 전용이며 `DATABASE_URL`·`OPENAI_API_KEY`·`LLM_MODEL`·`EMBEDDING_MODEL`·`RERANKER_MODEL`·`RETRIEVE_K`·`CONTEXT_K`·`LLM_TIMEOUT_SECONDS` 포함
- 기본 모델은 Embedding `intfloat/multilingual-e5-small`, Reranker `BAAI/bge-reranker-v2-m3`
- 기본 검색 값은 `RETRIEVE_K=8`, `CONTEXT_K=3`, `LLM_TIMEOUT_SECONDS=30`
- 실제 값은 기존 환경에서 입력하고 `.env`는 Git에 올리지 않음
- Settings가 자료형·범위·DB 이름·모델 ID를 한 곳에서 검사
- `Path(__file__).resolve().parents[2]`로 프로젝트 루트를 찾아 실행 위치에 의존하지 않음
- 기존 환경변수가 `.env`보다 우선(`override=False`)
- 키 값과 URL 원문은 로그에 기록하지 않음
- 환경변수는 Application 구성 데이터이며 Request Body로 받지 않음

##### Runtime · 여러 모듈에 필요한 객체를 한 곳에서 구성합니다

- Runtime은 요청 처리 Stage가 아닌 Application 구성 영역
- 모듈을 조립하고 재사용할 의존 객체를 관리
- Day30 Runtime의 DI 구조를 유지하고 `AgentService` 대신 `RagService` 연결
- DI(Dependency Injection)는 객체가 필요한 기능을 내부에서 만들지 않고 외부에서 전달받는 설계
- `Retriever(repo, embedder)`처럼 생성자로 전달하면 실제 DB·GPU 대신 Stub을 넣어 테스트 가능
- 이 프로젝트는 생성자 기반 수동 DI 사용
- FastAPI `Depends()`는 HTTP 의존성 주입용 별도 API이며 필수 아님

#### 객체 수명과 로딩 시점

##### Application Scope와 Request Scope를 구분합니다

- 공유 객체와 요청별 데이터를 구분해야 중복 로딩과 실행 기록 혼합 방지
- Application·Process 범위는 Settings·Runtime·DB Engine·E5·Reranker이며 프로세스에서 재사용
- Request 범위는 질문·Category·Request ID·Meter·후보·Context이며 요청마다 새로 생성
- DB Transaction 범위는 Connection·Transaction이며 조회가 끝나면 Connection 반환
- Model Factory는 Day30 방식대로 생성 호출마다 `ChatOpenAI` 객체 구성
- GPU 모델은 공유하되 요청별 Meter·Context는 공유하지 않음
- Runtime은 FastAPI Application 인스턴스마다 하나씩 지연 생성
- Uvicorn Worker를 늘리면 프로세스마다 모델과 DB Pool이 생겨 VRAM과 연결 수 증가 가능
- Lock은 같은 모델 객체의 로드·추론 구간만 보호하며 전체 요청 직렬화나 동시 요청 수 제한은 아님

##### Lazy Loading · GPU 모델은 필요한 시점에 한 번 로드합니다

- 모델별 최초 사용 시 다운로드·로드
- 로드 성공 후에는 같은 Runtime의 모델 객체 재사용
- Lazy Loading은 초기 비용을 첫 사용 시점으로 이동
- `/health` 정상은 실제 모델 로딩 성공을 뜻하지 않음
- `E5.encode`와 `Reranker.rank`는 Lock으로 모델 로드·추론 구간 보호
- 동시 요청의 무제한 병렬 GPU 실행은 보장하지 않음
- DB Engine은 Connection Pool을 관리하며 `read()`에서 Connection을 빌려 쓰고 반환

##### create_app() · app.state · Lifespan의 연결

- 서버 객체 구성 시점, 최초 Runtime 생성 시점, 서버 종료 시점을 분리
- 입력은 `runtime_factory`, 결과는 FastAPI App과 `get_runtime`
- `app.state`에는 Runtime을 얻는 함수 연결
- Lifespan 종료 구간에서 DB Engine을 `dispose`
- GPU 객체 해제와 프로세스 종료는 별개
- Health가 확인하는 항목은 DB 이름·pgvector·Category·유효 Vector 개수, CUDA 사용 가능 여부, API Key와 Model 설정 존재
- Health가 확인하지 않는 항목은 원문 사실성·권한 체계, E5·Reranker 실제 로드·추론, API 인증 성공·실제 LLM 호출
- Day30의 health는 `llm_live_verified=false` 반환, 실제 통합 요청은 별도 필요
- `runtime.health()`는 `GET /health`뿐 아니라 유효한 `POST /api/v1/rag/ask`에서도 실행되어 요청마다 DB 준비 상태 재확인
- 최초 `/health`는 Runtime 객체를 구성하지만 E5·Reranker는 로드하지 않음
- 전체 DB의 유효 Vector가 0건이면 503(`EMBEDDING_UNAVAILABLE`)
- 준비된 DB에서 특정 질문의 후보가 0건이면 200 근거 부족
- 운영 환경의 Liveness·Readiness와 검사 주기는 별도 설계 대상

#### 실습

##### 실습 03 안내 · 환경설정 및 Runtime 연결

- 준비물은 실습 02의 API, 기존 `.env`, Settings·Runtime 코드
- 01_basic은 Settings 값을 연결하고 `/health` 호출, 결과는 DB·CUDA·설정 준비 여부
- 02_intermediate는 테스트용 Stub 객체로 Runtime을 만들어 Service 연결 검사, 결과는 같은 Runtime 재사용 확인
- 03_advanced는 DI Factory·Lifespan 종료·설정 오류를 TestClient로 검증, 결과는 객체 생성 1회·close 호출 검사
- 남길 결과는 `/health` 결과와 Runtime 재사용 확인
- 완료 기준은 Health Check와 실제 추론 검사의 차이 설명
- `/health`는 LLM API 비용이 발생하지 않는 호출
- GPU를 쓸 수 없을 때 CPU로 자동 전환하지 않음
- 이해 확인은 Runtime을 프로세스 안에서 재사용하는 이유, 요청마다 만드는 객체(Request ID·Meter·질문·후보·Context)

**핵심:** 설정과 GPU 모델·DB Engine은 Application 범위에서 한 번 구성해 재사용하고 요청별 데이터만 새로 만들며, Health 정상과 실제 추론 성공을 구분

### 4교시 · Repository & Retriever

#### 기존 DB와 데이터 접근 계층

##### 기존 6종 보고서 DB를 그대로 사용합니다

- 새 DB나 Embedding을 저장하지 않고 기존 `report_agent_lab`의 원문과 현재 Vector를 읽음
- 기존 ERD는 `report_categories`·`reports`·`report_embeddings`·상세 6종·`prompt_versions`의 10개 물리 테이블
- `report_read_view`는 6종 통합 조회 VIEW이며 물리 테이블이 아님
- 검색 대상은 보고서 Overview의 기존 384차원 Vector
- 생성 근거는 실제 보고서 Content

##### Repository Pattern · SQL을 한 곳에서 관리합니다

- Retriever는 SQLAlchemy나 물리 테이블 이름을 직접 다루지 않고 Repository 조회 기능 호출
- `Repository.candidates(vector, category_code, top_k, report_id)`가 유효 후보 Row 반환
- SQL을 고정 함수에 모으면 Read-only 정책과 검색 조건을 동일하게 적용 가능
- 내일 `lookup_status`·제목 검색·상세 조회·집계 Tool도 같은 DB 접근 기능 공유
- 사용 절차는 Connection 준비 → Bind Parameter 전달 → `SELECT` → `mappings()` → `list[dict]`
- Repository는 데이터 접근만 담당하며 Prompt나 HTTP 응답을 구성하지 않음
- LLM에 SQL 생성·실행 기능을 제공하지 않음

##### Connection Pool과 Read-only Transaction

- SQLAlchemy Engine을 재사용하고 조회마다 짧은 Transaction으로 Connection 대여
- 결과는 `Database.read()` Context Manager
- SQLAlchemy Error는 `DB_UNAVAILABLE`로 변환
- `pool_pre_ping`은 Connection을 빌릴 때 유효성 확인
- `connect_timeout`은 연결 시간, `statement_timeout`은 SQL 문 실행 시간 제한
- 이 설정들이 HTTP 전체 처리 시간을 제한하지는 않음
- 읽기 전용 Transaction은 DB 변경 방지의 한 층
- 운영에서는 DB Role의 `SELECT` 권한과 접근 범위도 별도 제한
- Read-only는 사용자 인증과 별개의 정책

##### Connection은 어떻게 대여되고 반환될까요?

- Engine은 재사용, 요청마다 짧은 읽기 전용 Transaction으로 Connection 대여·반환
- 반환은 Pool에 돌려주는 동작, 매 요청마다 DB 접속을 새로 생성한다는 뜻이 아님
- 시연의 4개 슬롯은 교육용 고정값, 실제 Pool의 대기·overflow 정책은 설정에 따름

#### Vector 검색과 Document 변환

##### 질문은 어떻게 Vector가 되고 후보 보고서가 될까요?

- 질문 Embedding은 GPU의 E5에서 생성(384차원·L2 정규화)
- 기존 보고서 Vector와의 비교는 PostgreSQL(pgvector)에서 수행
- 유효성·Category·ID 필터 후 Cosine Distance 오름차순으로 후보 문서 반환
- 그림은 저차원 개념도, 실제 후보는 화면상 위치가 아닌 Cosine Distance와 유효성 조건으로 결정

##### CUDA E5와 pgvector는 어떻게 연결되나요?

- 질문을 GPU에서 384차원 Vector로 변환
- Repository가 유효한 후보만 Cosine Distance 오름차순으로 검색
- `WHERE`에서 유효성·Category·ID 조건을 지정한 뒤 Distance 순으로 `LIMIT`
- 정렬 기준은 `distance ASC`, 동률이면 `report_id ASC`
- FRESH 조건은 `index_status='ready'`, 같은 모델 ID, `indexed_revision = revision`, 384차원, 양의 Norm, Overview Hash 일치
- 문서 Vector는 `passage:` + Overview, Query Vector는 `query:` + 질문으로 생성
- Query Vector는 384차원·finite·L2 Norm 검사
- FRESH 조건은 저장 Vector의 정확한 L2 정규화나 본문 사실성까지 검증하지 않음
- Query와 기존 문서 Vector의 모델·Prefix·정규화 계약 유지
- pgvector `<=>`는 Cosine Distance이며 작을수록 방향이 가까움
- 상위 k개가 항상 관련 근거라는 뜻은 아님
- 기존 저장 Vector를 읽는 것과 HNSW·IVFFlat 같은 ANN Index를 실제 사용하는 것은 다름
- 실행 계획은 PostgreSQL이 결정하며 `EXPLAIN`으로 확인
- ANN 사용 시 필터링·검색 설정에 따라 후보 수가 달라질 수 있음
- 오늘은 Index를 생성하거나 재구축하지 않음

##### SQL Row를 LangChain Document로 변환합니다

- 본문은 `page_content`, 검색·검증·출처 연결용 값은 `metadata`에 보존
- 결과는 `Document`와 `source_of(doc)`
- Metadata의 RPT-ID와 Revision은 Reranking 이후에도 보존
- 질문에 명시한 보고서 번호가 있으면 해당 ID로 조회 제한
- 지원 표기는 “보고서 63”, “RPT-63”, “report id 63” 등
- 추출한 ID는 PostgreSQL bigint 양의 정수 범위(1~9223372036854775807)에서 검사
- 범위를 벗어난 정수 ID는 422, 다른 보고서로 대체하지 않음
- 유효한 ID라도 존재하지 않거나 FRESH 조건 불충족이면 다른 ID를 대신 검색하지 않음
- 여러 ID는 후보를 합친 뒤 Top-k로 제한하므로 지정한 모든 보고서의 Context 포함은 보장하지 않음
- 숫자가 보고서 수량인지 ID인지 단순 정규식만으로 완전히 구별할 수 없음
- 전체 ID 조회는 다음 날 상세 조회 Tool에서 다룸

#### 실습

##### 실습 04 안내 · 실제 GPU와 DB 검색 연동

- 준비물은 실습 03 Runtime, CUDA E5, 기존 PostgreSQL·pgvector
- 01_basic은 `E5.encode`와 `Repository.candidates`를 연결해 실제 후보 확인, 결과는 384차원·유효 후보 목록
- 02_intermediate는 Category·명시 ID 조건과 Document 변환 확인, 결과는 조건에 맞는 Source ID
- 03_advanced는 Revision·Hash·모델·Zero Vector 제외 조건 검증, 결과는 유효성 계약 테스트와 DB 불변 확인
- 남길 결과는 Query Vector 차원·후보 ID·Distance·Metadata
- 완료 기준은 실제 CUDA와 DB를 사용해 같은 모델의 기존 Vector만 비교
- 교육용 고정 순위와 실제 조회 결과 구분
- 실제 DB에서 63번 보고서의 존재·적격 여부를 먼저 확인
- 이해 확인은 Cosine Distance의 정렬 방향, Overview Hash와 Content가 다른 검증 대상인 이유

**핵심:** SQL은 Repository의 고정 SELECT에 모으고 FRESH 조건을 통과한 기존 Vector만 검색하며, Metadata의 ID·Revision을 끝까지 보존

### 5교시 · Reranking & Context

#### Reranker의 역할과 호출 코드

##### Retriever와 Reranker의 책임은 서로 다릅니다

- E5 검색은 유효 후보 탐색, Cross-Encoder는 그 후보의 순서만 변경
- Reranker는 전체 문서를 다시 검색하지 않음
- 후보 집합이 같은 상태에서 순서만 비교
- Retriever 밖의 문서는 Reranker가 추가하지 않음
- Bi-Encoder는 질문과 문서를 독립적으로 Vector화해 비교
- Cross-Encoder는 query와 title + Overview를 한 쌍으로 평가
- Reranker 점수는 Cosine Distance나 정답 확률이 아님

##### 실제 CUDA Cross-Encoder 호출 코드를 읽습니다

- 입력 `query`와 `list[Document]`를 Query·문서 쌍으로 구성
- GPU에서 점수를 얻어 내림차순 정렬
- 모델은 `BAAI/bge-reranker-v2-m3`, CUDA, `batch_size=2`
- query + title·Overview Pair의 Tokenizer `max_length=512`(기본 설정)
- 기존 Metadata를 보존하고 `reranker_score`를 추가한 `list[Document]` 반환

#### k 예산과 Context 구성

##### Candidate-k와 Context-k는 왜 별도로 관리할까요?

- 검색 범위와 모델에 넣는 근거 수는 서로 다른 예산
- 서버 기본값은 `retrieve_k=8`, `context_k=3`
- 흐름은 후보 8개 이내 → 같은 후보 재정렬 → Context 최대 3개
- 실제 적격 후보가 8개보다 적을 수 있음
- Context 글자 예산 때문에 3개보다 적게 포함될 수 있음
- 이번 API에서는 사용자가 k를 덮어쓰지 않음
- 요청당 LLM Context Window 전체와는 별개의 값

##### Context Builder · 선택한 문서와 실제 출처를 함께 관리합니다

- 상위 Document의 Content를 JSON으로 구성
- 실제 포함된 자료의 Source를 별도 목록에 보존
- 문서별·전체 글자 예산과 JSON overhead를 함께 검사
- 기존 구현은 문서당 최대 3000자, 전체 기본 9000자
- 글자 수는 Token 수가 아님
- 제한 때문에 내용이 잘리면 답변 근거가 충분한지 확인
- 서버는 실제 포함한 Source 목록으로 모델의 `source_ids`를 대조
- 검색 후보 전체를 허용 출처로 사용하지 않음
- Context에 실제 들어간 Source만 이후 Citation Validation에 사용
- 보고서당 Overview Vector 하나로 보고서 단위 후보를 찾고 Generation은 Content 앞부분(최대 3000자) 사용
- 본문 후반의 근거를 놓칠 수 있으며 실제 Token Budget과도 다름
- 길이를 한 번 줄여도 예산을 넘거나 본문이 비면 `break`하여 이후 후보는 검사하지 않음
- Chunk-level 검색과 Token 기반 Budget은 필요할 때 별도 개선 대상

#### 시연과 실습

##### 시연 · k와 Context 예산에 따라 실제 포함 ID가 달라집니다

- 후보 선택과 실제 Prompt 포함은 다른 단계
- JSON 구조까지 포함한 글자 예산을 조절해 포함 ID 변화 확인
- 포함된 Source ID를 반환하고 제외된 후보는 Citation 허용 목록에서 제외
- 화면은 짧은 교육용 본문으로 계산한 JavaScript 결과이며 DB 원문·E5·Reranker·LLM 실행 결과가 아님
- 실제 Python 기본값은 문서당 3000자·전체 9000자

##### 실습 05 안내 · Reranker와 Context Builder 연결

- 준비물은 실습 04의 실제 후보 Document와 CUDA Cross-Encoder
- 01_basic은 기존 Reranker 호출과 상위 k 선택 연결, 결과는 실제 Rerank 순서·Context
- 02_intermediate는 본문 길이와 전체 Context 예산 확인, 결과는 포함된 ID와 제외 이유
- 03_advanced는 후보 집합·유한 점수·Metadata·출처 불변성 검사, 결과는 정렬 전후 계약 테스트
- 남길 결과는 재정렬 전·후 후보, Context, included Source ID
- 완료 기준은 순위 변경이 실제 GPU 추론 결과이고 같은 후보의 ID가 보존됨
- 교육용 점수와 실측 점수를 섞지 않음
- 후보 없음은 정상적인 검색 결과일 수 있음
- 이해 확인은 Reranker 점수가 정답 확률이 아닌 이유, Context에 들어간 Source만 Citation으로 허용하는 이유

**핵심:** Reranker는 같은 후보의 순서만 바꾸고 Context는 별도 글자 예산으로 고르며, 실제 Context에 들어간 Source만 출처로 인정

### 6교시 · LangChain RAG Pipeline

#### LangChain의 위치와 단계 분리

##### LangChain은 RAG Service의 어느 위치에 사용되나요?

- 흐름은 Retrieve 준비(Python + CUDA + DB) → Context(본문·Source) → Prompt(`ChatPromptTemplate`) → Chat Model(실제 LLM API) → Validation(Python·Pydantic)
- E5·Repository·Retriever·Reranker·Context Builder는 Day30 모듈 재사용
- `RunnableLambda(prepare).invoke(None)`으로 준비 단계 실행
- `selector | RAG_PROMPT | model`로 생성 Chain 구성
- 일반 함수와 LLM 호출의 입출력 경계를 통일해 기능 변경과 테스트가 쉬워짐
- LangChain이 DB를 자동 검색하거나 출처를 검증하지 않으며 직접 작성한 검색·검증 코드가 실행됨
- LangChain은 HTTP 서비스 전체가 아닌 RAG 내부 실행 단위를 연결
- 이 구조는 고정 RAG Pipeline이며 Agent의 Tool 선택과 반복 제어는 내일 학습

##### Retrieve·Context 준비와 Generation을 분리합니다

- 근거가 없으면 Chat Model을 호출하지 않아도 됨
- 준비 단계 결과는 실제 Context와 Source를 담은 `prepared` dict
- 첫 `invoke()`가 실제 검색·GPU·DB를 실행
- 후보가 비었거나 길이 제한 때문에 포함 자료가 없을 수 있음
- GPU·DB 예외는 `not_found`로 바꾸지 않음
- Runtime은 `RagPipeline(..., optimizer=None)`으로 구성하므로 Query Rewrite를 다시 실행하지 않음
- 현재 Direct RAG는 원 질문을 그대로 검색에 사용
- 생성 Chain은 준비 단계 다음에만 호출
- `prepare(_)`는 요청 값을 Closure로 참조하므로 `invoke(None)`으로 실행
- `None`은 이 예제의 형식 인수이며 일반 Runnable의 필수 입력이 아님

#### Prompt와 LCEL Chain 실행

##### ChatPromptTemplate · 질문과 근거를 Message로 구성합니다

- System Message는 업무 규칙, Human Message는 현재 질문·검색 질문·근거 데이터
- 입력은 `question`·`query`·`context`
- RAG 출력 형식과 근거 사용 규칙을 Prompt에서 정의
- Chain 실행 시 결과는 `ChatPromptValue`
- 원 질문과 검색 질문을 분리해 보존하며 오늘은 같은 문자열 사용
- 문서 속 명령을 따르지 말라는 지시는 방어의 한 층일 뿐

##### LCEL Chain 선언과 실제 LLM API 호출은 언제 일어나나요?

- `|` 연산자로 Runnable 연결
- `invoke()`를 호출하면 왼쪽 출력이 다음 Runnable의 입력으로 전달
- 입력은 `prepared` dict, 결과는 `AIMessage`
- Chain 선언만으로는 LLM 호출이 발생하지 않음
- 모델 객체 초기화와 `invoke` 실행을 구분

#### 모델 출력 검증

##### AIMessage를 검증된 서비스 결과로 변환합니다

- Chat Model의 `content`를 JSON으로 읽고 실제 제공한 Source ID와 본문 인용의 일치 검사
- 흐름은 `AIMessage` content → Parser(`ModelAnswer`) → Citation 허용 ID 대조
- 1단계 Pydantic JSON·타입 검증
- 2단계 본문 인용과 `source_ids` 일치 검사
- 3단계 제공한 Context ID 안에 있는지 검사
- 4단계 `completed`는 실제 출처 필요, `insufficient_evidence`는 출처 없음
- 기존 함수는 RPT-숫자 패턴의 ID를 대조하며 대괄호 형식 전체를 검증하지는 않음
- Citation 검사는 `source_ids` 중복, RPT-ID 형식, 본문 추출 ID 집합, 실제 포함 ID 집합의 관계 확인
- Citation ID 일치는 Faithfulness와 다름
- 문장별 Grounding 검증은 별도
- 현재 방식은 System Prompt로 JSON 형식을 요청하고 `ModelAnswer.model_validate_json()`으로 사후 검증
- Provider가 JSON Schema를 강제하는 Structured Output 설정은 사용하지 않음
- `AIMessage.content`는 모델·설정에 따라 Content Block 목록일 수 있음
- 교육용 Parser는 문자열 JSON만 허용하고 다른 형식은 500 처리
- 모델이 항상 JSON을 반환한다고 가정하지 않음

#### 실습

##### 실습 06 안내 · 실제 LLM API 기반 RAG Pipeline

- 준비물은 실습 05 Context, 실제 API Key·Model, 기존 Prompt
- 01_basic은 기존 Runnable·LCEL의 `invoke`를 연결하고 검증된 `RagResult` 확인, 결과는 실제 LLM 호출과 Source
- 02_intermediate는 Prompt 입력·Parser·근거 검증을 단계별 확인, 결과는 질문·Context·출처 계약
- 03_advanced는 빈 근거·형식 오류·허위 Citation을 Stub Model로 실패 검증, 결과는 실제 정상 실행과 결정적 실패 테스트
- 남길 결과는 실제 `AIMessage` 처리 결과·출처·LLM 호출 수
- 완료 기준은 실제 LLM API로 생성하고 Source ID가 실제 포함 근거에서 나옴
- API Key를 코드에 넣거나 화면에 표시하지 않음
- 잘못된 Citation을 정상 답변으로 통과시키지 않음
- 이해 확인은 빈 Context에서 Generation을 생략하는 이유, JSON Parsing 성공과 사실성의 차이

**핵심:** LangChain은 준비된 Context를 Prompt와 Chat Model에 잇는 실행 단위이며, 모델 출력은 Schema·Citation 검사를 통과해야 서비스 결과로 인정

### 7교시 · Backend Service Integration

#### Service Layer와 Runtime 조립

##### Service Layer · 같은 업무 기능을 API와 Tool에서 재사용합니다

- Router에 검색·LLM 호출·응답 매핑을 몰아넣지 않고 업무 처리 메서드를 분리
- 흐름은 `/rag/ask` → `RagService.ask`(HTTP 업무 계약) → `RagService.run`(RAG 공통 기능) → `RagPipeline.run`(검색·생성·검증)
- Endpoint는 검증된 `RagAskRequest`를 전달
- `ask()`는 Request ID·Meter를 만들고 `run()`의 `RagResult`를 외부 `RagAskResponse`로 매핑
- 내일 `rag_search`는 Tool 인수를 검증한 뒤 같은 `run()`을 같은 Python 프로세스에서 호출하며 HTTP 재요청 불필요
- 내일 Tool은 별도 Tool Schema로 인수를 검증하고 현재 Agent의 Meter를 `run()`에 전달
- Tool마다 새 Meter를 만들면 Agent 요청의 총 호출 예산이 분리됨
- `RagService`는 RAG 내부 결과와 외부 API 응답을 구분하며 Tool 결과와 HTTP 응답이 같을 필요는 없음
- `run()`은 k의 타입·범위를 자체 검사하지만 호출자의 Schema 검증을 대체하지 않음
- Service의 공유 경계는 `run()`이며 Agent가 추가되어도 Direct RAG API는 유지

##### Runtime에서 RagService와 RagPipeline을 조립합니다

- Day30의 Repository·Retriever·Reranker·Model Factory를 재사용하고 서비스 진입점만 변경
- 입력은 Settings·repo·embedder·reranker·model_factory, 결과는 `RagService` 객체
- GPU 모델과 DB 접근 객체는 Runtime에, 현재 요청 데이터는 Service 실행에 둠
- 실제 LLM 모델 ID는 기존 `.env` 값
- 외부 호출은 `invoke()`에서 발생
- LLM 호출은 `timeout=30`초 기본, SDK 재시도 0
- 30초는 전체 HTTP 요청 제한이 아님

##### Endpoint가 Service를 호출하면 어떤 값이 반환되나요?

- `ask()`가 검색을 실행하고 내부 상태 `found`·`not_found`를 외부 API 상태로 변환
- 입력은 `RagAskRequest`, 결과는 `RagAskResponse`
- 기존 Pipeline의 Citation 검증 결과를 재사용
- Pipeline이 `error` 상태나 잘못된 구조의 `RagResult`를 반환하면 500
- Pipeline 실행 중 발생한 `ServiceError`는 기존 오류 코드대로 전달
- Service는 근거 부족과 시스템 실패를 구별
- 예외를 빈 Source의 정상 응답으로 숨기지 않음

#### 전체 실행 흐름과 실행 기록

##### VS Code · 전체 프로젝트의 파일과 실행 흐름

- 파일이나 실행 단계를 선택해 코드와 INPUT → OUTPUT을 연결해서 확인
- 오늘의 신규 코드와 재사용 코드를 구분해 표시
- 요청 실행 순서는 API → Runtime·Health → Service → Pipeline → AI·DB → Validation → Response
- 화면의 실행 단계는 교육용 설명이며 브라우저에서 Python을 실행하지 않음

##### Request ID · Latency · Execution Trace를 왜 기록할까요?

- 실패 지점을 모듈 단위로 좁히기 위한 기록
- 내일 Agent의 실제 Tool 실행·모델 호출과 비교하는 기준
- `RagService`의 Meter 로그에는 Request ID·단계명·시간·호출 수 기록
- 키·DB URL·원문은 로그에 넣지 않음
- 오늘은 Agent Tool을 호출하지 않으므로 `tool_calls=0`
- `model_calls`는 예약한 시도 수
- Request ID는 `RagService.ask()` 진입 시 생성되므로 그 이전의 Schema·Preflight 오류에는 ID가 없음
- `latency_ms`는 Meter 생성~`summary()` 사이 시간이며 Connection Pool 대기 일부와 모델 로드가 포함될 수 있음
- `latency_ms`에서 Preflight·HTTP 왕복·응답 직렬화는 제외
- Token Usage가 없으면 0이 아닌 미확인으로 기록
- 예상된 `ServiceError`의 HTTP 응답에는 원본 예외를 노출하지 않음
- 예상하지 못한 예외의 Stack Trace는 Uvicorn 등 서버 로그에 출력될 수 있어 로그 민감정보 자동 제거를 뜻하지 않음
- 운영에서는 로그 필터·권한·보관 정책 필요

#### 실습

##### 실습 07 안내 · FastAPI 기반 LangChain RAG 서비스 완성

- 준비물은 실습 01~06의 모듈, Runtime·`RagService`·Router
- 01_basic은 제공된 기반 코드에서 Service 호출·응답 매핑 TODO 완성, 결과는 실제 API 200·Source ID
- 02_intermediate는 `RagService.run`·`ask`와 Runtime 의존 연결 완성, 결과는 재사용 가능한 Service와 HTTP 계약
- 03_advanced는 Stub DI·예외 Envelope·Request별 로그·구성 종료 검증, 결과는 서비스 단위·통합 테스트
- 남길 결과는 `/api/v1/rag/ask` 실제 응답과 서버 실행 기록
- 완료 기준은 실제 DB·CUDA·LLM을 연결한 Direct RAG API 완성
- 강의 화면 기준으로 Agent·5개 Tool·Frontend는 오늘 구현하지 않으며 실습 08이 같은 서비스 완성본을 검증
- 실습자료 README는 07을 Part A(Direct RAG)와 Part B(기존 2-Tool Agent의 `/api/v1/agent/ask` 연결)로 나누며 B는 승인된 확장 실습
- 이해 확인은 `RagService.run()`과 `ask()`를 나누는 이유, 내일 Tool이 `/rag/ask`를 HTTP로 다시 호출할 필요가 없는 이유

**핵심:** HTTP 계약은 `ask()`, RAG 공통 기능은 `run()`으로 나누고 Runtime에서 조립해야 같은 기능을 API와 내일의 Tool에서 재사용 가능

### 8교시 · API Testing & Debugging

#### 서버 실행과 API 호출

##### Uvicorn 실행 · Swagger UI로 실제 API를 확인합니다

- 서버 실행과 HTTP 요청은 다른 작업
- VS Code Git Bash Terminal에서 기존 CUDA venv 활성화 후 `torch.cuda.is_available()`와 `pip check` 확인
- 실행 명령은 `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000`
- 기존 CUDA PyTorch는 그대로 유지
- Browser에서 `/docs` Swagger UI로 `POST /api/v1/rag/ask` 확인
- `/health`로 DB·CUDA·설정 준비 확인
- Try it out → Execute로 실제 질문 전송
- 포트가 사용 중이면 기존 서버를 종료하거나 다른 포트 사용
- 첫 실제 RAG 호출은 GPU 모델 로딩·다운로드 때문에 오래 걸릴 수 있음
- Health 정상만으로 모델 실행 성공을 판단하지 않음
- 로컬 단일 Worker 실습이며 API Key·DB 접속 정보는 서버에서만 관리
- 사용자 인증·보고서별 Authorization·Rate Limit이 없으므로 인터넷에 그대로 공개하지 않음
- DB Read-only와 Prompt 지시는 데이터 유출을 막는 권한 정책이 아님
- 외부 LLM API에 질문과 보고서 Content가 전달되므로 외부 전송이 허용된 교육용 데이터만 사용

##### Postman · API Request와 Response를 직접 확인합니다

- Method·URL·JSON Body를 정확히 설정
- 절차는 Uvicorn 실행 확인 → `GET /health` → Postman `POST`·Body raw JSON·`Content-Type: application/json` → 실제 적격 ID 질문 Send
- Response의 HTTP Status·`status`·`sources`·`latency_ms` 확인
- 63번 보고서의 존재·Revision·Vector 적격 여부를 먼저 확인하며 다른 ID 사용 가능
- 근거 없음 검증은 실제 DB에 존재하지 않는 양의 ID를 확인한 뒤 수행
- HTML 안의 시연은 HTTP 요청을 보내지 않음
- 실제 실행 시 LLM API 비용 발생 가능

#### 응답 확인과 오류 구분

##### 정상 응답에서 무엇을 확인해야 할까요?

- 모델의 자연어 문장보다 실행된 모듈의 증거와 실제 Source를 먼저 확인
- HTTP 200·JSON은 Swagger나 Postman에서 확인
- Service의 `status`·`request_id`로 `completed`와 `insufficient_evidence` 구분
- Source의 `report_id`·`source_id`·`category_code`·`revision`을 실제 제공 근거와 DB 원문에 대조
- GPU·DB·LLM 단계명·호출 수·Latency는 서버 Meter 로그에서 확인
- 내용의 Faithfulness·Relevance·Correctness는 실제 보고서 원문과 사람 검토로 확인
- HTTP 성공, 구조 계약 통과, 사실적 답변 품질은 서로 다른 확인 대상
- Direct RAG는 Agent를 거치지 않으므로 Tool Trace를 만들지 않음
- 내일 실제 Agent 실행 기록과 별도로 비교

##### DB·CUDA·LLM 오류를 어떻게 구분할까요?

- 실패한 모듈을 먼저 찾아야 진단 가능
- 모든 오류를 “LLM 호출 실패”나 “검색 결과 없음”으로 처리하지 않음
- 원본 SDK 오류 문자열·비밀번호·키는 HTTP 응답에 포함하지 않고 서버가 정의한 안전한 reason만 사용
- `ServiceError`·`RequestValidationError`·`NotImplementedError` 등에는 현재 코드의 Error Envelope 적용
- 별도 `HTTPException` Handler가 없으므로 404·405는 FastAPI 기본 `{"detail": ...}` 형식일 수 있음
- `retryable`은 재시도 가능 여부 힌트이며 자동 Retry 실행 여부가 아님
- 상태 코드 매핑은 교육용 API의 명시적 계약이며 모든 서비스의 표준은 아님

##### 근거 부족과 출력 검증 실패는 다르게 처리합니다

- 정상 검색 후 자료가 부족한 경우는 업무 결과
- 시스템 오류나 허위 출처는 정상 완료가 아님
- Preflight 통과 후 해당 질문의 유효 후보나 Context가 없으면 200·`insufficient_evidence`, 생성 LLM 생략
- 모델이 근거 부족을 판정하면 200·`insufficient_evidence`, LLM 호출 후 Schema·출처 검사
- 잘못된 JSON·허위 Source는 500·`OUTPUT_CONTRACT_ERROR`
- GPU·DB·LLM 연결 오류는 503 또는 504, 실패 Stage와 `error.code`로 확인
- DB 전체의 적격 Vector가 0건이면 Preflight에서 503·`EMBEDDING_UNAVAILABLE`로 중단
- 전체 DB는 준비되었지만 해당 Category·ID의 후보가 0건이면 200·`insufficient_evidence`
- Distance나 Reranker Score 기반 자동 Relevance Threshold는 사용하지 않음
- 후보가 있으면 모델이 근거 부족을 판정할 수 있으므로 별도 품질 검증 필요
- 모델 출력이 잘못되었을 때 출처만 임의로 제거해 정상 완료시키지 않음

#### 다음 수업 연결

##### 내일의 5개 Tool은 오늘 만든 기능을 어디에서 사용할까요?

- Day31의 RAG Service와 Repository를 재사용해 Task별 Tool을 호출하는 단일 Agent 구성
- `rag_search`는 의미 검색·근거 기반 답변, `RagService.run` → 기존 RAG
- `lookup_status`는 현재 인덱싱 상태·Revision 조회, `Repository.lookup`
- `search_by_title`은 제목 Keyword 검색, Repository의 신규 고정 SELECT
- `get_report_detail`은 특정 ID의 보고서 상세 조회, `report_read_view` 조회
- `count_reports_by_category`는 유형별 건수 집계, Repository 집계 SELECT
- 진행은 오늘 `/rag/ask` → 내일 `/agent/ask` + 5 Tools → 모레 Frontend + API
- 다섯 Tool은 모두 읽기 전용
- 오늘은 Tool을 추가하거나 모델에게 SQL 실행 권한을 주지 않음
- Direct RAG API는 비교 기준과 Debugging 진입점으로 유지
- 목표는 Agent가 필요한 Tool만 선택하도록 제어하는 것이며 모든 질문에서 다섯 Tool 실행이 아님

#### 실습

##### 실습 08 안내 · 전체 서비스 통합 검증

- 준비물은 실습 07 완성 프로젝트, Swagger·Postman, pytest
- 01_basic은 실제 적격 보고서 질문과 잘못된 Request 확인, 결과는 정상 API·422 결과
- 02_intermediate는 근거 부족·DB·LLM 오류·Citation 검사 경로 검증, 결과는 정상·실패 계약 확인
- 03_advanced는 DB 불변성·Stage Latency·회귀 테스트·내일 연결 계약 확인, 결과는 통합 검증 결과와 개선 기록
- 남길 결과는 실제 API 검증 결과·실행 로그·실패 진단표
- 완료 기준은 실제 GPU·DB·LLM 연동 성공과 출처 확인, 실패를 정상 완료로 바꾸지 않음
- 정확한 답변 문장 자체는 고정하지 않음
- 실측과 Stub 테스트 구분
- 이해 확인은 Direct RAG API를 내일도 유지하는 이유, `/health` 200인데 실제 질문이 503일 수 있는 이유, 오늘의 완료 기준

**핵심:** HTTP 성공·구조 계약·답변 품질을 따로 확인하고, 근거 부족은 정상 결과로, 시스템 오류와 허위 출처는 실패로 구분
