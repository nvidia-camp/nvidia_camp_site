# Day32 강의구조와 핵심설명 · LangChain Agent & Tool Control

- 원자료: `Day32_20261201.html` · 2026.12.01 (화) · Day 32 · 생성형 AI·LLM 및 RAG 엔지니어링
- 범위: 표지·목차 2개, 8교시 50개 화면. 총 52개 화면
- 교시는 HTML의 Chapter 01~08에 대응하며 교시 제목은 `chapters[].name` 원문 표기
- 교시 아래 학습 주제와 ‘도입’ 묶음은 정리를 위해 붙인 편집 표현. 화면 제목은 원문 유지

## 강의 목차

```text
LangChain Agent & Tool Control
├─ 도입
│  ├─ LangChain Agent & Tool Control
│  └─ 목차
├─ 1교시 · Agent Architecture
│  ├─ 서비스 전체 구조와 3일 일정
│  │  ├─ 전체 지도 · 5개 Tool은 어디에서 실행될까요?
│  │  └─ 3일간 동일한 서비스를 발전시킵니다
│  ├─ 2개 Tool에서 5개 Tool로 확장
│  │  ├─ 2개 Tool에서 5개 Tool로 확장합니다
│  │  └─ 하나의 Agent와 다섯 개의 업무 모듈
│  ├─ 프로젝트 구조
│  │  └─ 프로젝트 구조와 변경 대상 파일
│  └─ 실습
│     └─ 실습 01 안내 · 기존 FastAPI Agent 확인
├─ 2교시 · Tool Design & Schema
│  ├─ Task와 Tool 계약
│  │  ├─ Task를 먼저 정의하고 Tool의 책임을 정합니다
│  │  └─ Tool 이름 · Description · Input Schema · Output Contract
│  ├─ 인수 검증과 호출 ID
│  │  ├─ Pydantic args_schema · 모델의 인수를 검증합니다
│  │  └─ InjectedToolCallId · 실행 증거를 같은 ID로 연결합니다
│  ├─ 의존 객체 주입
│  │  └─ Tool Factory · 서버의 의존 객체는 모델 인수가 아닙니다
│  └─ 실습
│     └─ 실습 02 안내 · 신규 Tool Schema 설계
├─ 3교시 · SQL Tool Implementation
│  ├─ ERD와 DB 접근 위치
│  │  └─ 기존 ERD에서 신규 Tool의 DB 접근 위치를 확인합니다
│  ├─ 신규 SQL Tool 3개
│  │  ├─ search_by_title · 제목의 정확한 포함 문자열 검색
│  │  ├─ get_report_detail · 정확한 ID의 상세 정보 조회
│  │  └─ count_reports_by_category · 실제 등록 보고서 수 집계
│  ├─ Repository 계약과 구현 흐름
│  │  ├─ Repository 반환과 Pydantic 계약을 연결합니다
│  │  └─ VS Code · 세 신규 SQL Tool의 구현 흐름
│  └─ 실습
│     └─ 실습 03 안내 · 실제 PostgreSQL Tool 구현
├─ 4교시 · Tool Registration & Selection
│  ├─ 기존 Agent 변경과 Tool 등록
│  │  ├─ 기존 AgentService에서 변경할 부분을 찾습니다
│  │  └─ create_agent에 5개 Tool을 연결합니다
│  ├─ 모델의 Tool 선택
│  │  ├─ System Prompt와 Description은 모델 판단을 돕습니다
│  │  └─ Task별 Tool Selection · 필요한 기능만 선택합니다
│  ├─ Tool 실행 확인
│  │  └─ AIMessage는 실행 요청이지 실행 성공 증거가 아닙니다
│  └─ 실습
│     └─ 실습 04 안내 · 5개 Tool 기반 Agent 구성
├─ 5교시 · Multi-step Tool Calling
│  ├─ 단일·복합 Task와 호출 순서
│  │  ├─ Single-tool Task와 Multi-tool Task
│  │  ├─ 독립적인 복수 Tool 호출 · 병렬 가능성
│  │  └─ Sequential Calling · 앞선 결과가 다음 Tool의 입력이 됩니다
│  ├─ 메시지 대조와 파일별 실행 흐름
│  │  ├─ AIMessage · ToolMessage · Tool Call ID의 관계
│  │  └─ VS Code · 복합 업무의 파일별 실행 흐름
│  └─ 실습
│     └─ 실습 05 안내 · 단일·복합 Task 처리
├─ 6교시 · Agent Execution Control
│  ├─ 모델과 서버의 책임 구분
│  │  ├─ 모델 판단 영역과 서버 제어 영역을 나눕니다
│  │  └─ 모델은 제안하고 서버는 실행을 통제합니다
│  ├─ Middleware와 호출 상한
│  │  ├─ Middleware · 실행 중간에 정책을 적용하는 구조
│  │  ├─ ToolCallLimitMiddleware · 반복 호출 상한
│  │  └─ ModelCallLimitMiddleware · 중첩 LLM 호출을 구분합니다
│  ├─ 오류와 실행 종료
│  │  └─ Timeout · ToolException · 실행 종료를 구분합니다
│  └─ 실습
│     └─ 실습 06 안내 · 호출 상한 및 실패 검증
├─ 7교시 · Backend Integration & Validation
│  ├─ Service 재사용과 출력 계약
│  │  ├─ Runtime과 기존 Service는 그대로 재사용합니다
│  │  └─ Tool Output Contract · 형식과 업무 범위를 모두 검증합니다
│  ├─ 실행 증거와 완료 판단
│  │  ├─ Execution Ledger · 세 가지 실행 증거를 대조합니다
│  │  └─ Task 완료 조건 · completed를 모델에게 맡기지 않습니다
│  ├─ 전체 파일 실행 흐름
│  │  └─ VS Code · 전체 프로젝트의 파일과 실행 흐름
│  └─ 실습
│     └─ 실습 07 안내 · 5개 Tool Agent API 완성
└─ 8교시 · Testing & Debugging
   ├─ API 실행과 호출 수 비교
   │  ├─ Swagger · Postman으로 실제 Agent API를 검증합니다
   │  └─ Task별 실제 실행 경로와 호출 수를 비교합니다
   ├─ 상태 구분과 Debugging
   │  ├─ 정상 결과 · 결과 없음 · 부분 완료 · 실행 오류
   │  └─ Debugging · 잘못된 Tool 선택과 실제 실행 실패를 구분합니다
   ├─ 다음 수업 연결
   │  └─ 내일 Frontend에 연결할 API 계약
   └─ 실습
      └─ 실습 08 안내 · 5개 Tool Agent 전체 검증
```

## 핵심 설명

### 도입

##### LangChain Agent & Tool Control

- 기존 Report Agent에 5개 Tool을 연결하고 실행을 제어하는 Day32 표지

##### 목차

- Agent Architecture → Tool 설계 → SQL Tool → 등록·선택 → 복합 호출 → 실행 제어 → Backend 통합 → 검증 순서의 8개 Chapter 구성

### 1교시 · Agent Architecture

#### 서비스 전체 구조와 3일 일정

##### 전체 지도 · 5개 Tool은 어디에서 실행될까요?

- 어제의 Backend와 RAG Pipeline 유지, 오늘은 단일 Agent의 업무 기능 확장
- Task에 따라 필요한 Tool만 선택
- 실제 결과와 완료 조건은 서버가 검증
- 지도는 논리 구조이며 외부 LLM의 호출 역할은 2개

##### 3일간 동일한 서비스를 발전시킵니다

- 11/30 Day31은 Direct RAG와 2개 Tool
- 12/01 Day32는 5개 Tool과 제어·검증
- 12/02 Day33은 Frontend와 End-to-End 연결
- Runtime·FastAPI·Direct RAG와 E5·Cross-Encoder·pgvector는 유지
- 오늘 변경 대상은 신규 SQL Tool 3개, TaskScope, Validator, Tool 계약, Trace, 정형 결과
- 기존 2개 Tool의 정상 실행을 먼저 확인
- SQL 전용 Tool은 GPU 추론이 없지만 현재 공통 Preflight는 CUDA와 적격 Vector도 검사
- 새 DB·재인덱싱·MCP·LangGraph 직접 구현은 불필요

#### 2개 Tool에서 5개 Tool로 확장

##### 2개 Tool에서 5개 Tool로 확장합니다

- Tool은 모델이 호출할 수 있도록 제공한 제한된 업무 기능
- 다섯 개의 Agent를 만드는 구조가 아님
- `rag_search`는 문서 내용의 의미 기반 검색·요약
- `lookup_status`는 현재 인덱싱 상태·Revision·Embedding Freshness 조회
- `search_by_title`은 제목의 포함 문자열 검색
- `get_report_detail`은 특정 ID의 상세 정보와 본문 Preview 조회
- `count_reports_by_category`는 유형별 등록 건수 집계
- 정형 DB 조회에 생성 LLM을 추가할 필요 없음
- 설비·장애 티켓 예시는 설계 원리를 설명하는 업무 시나리오이며 실습 DB는 기술보고서 DB

##### 하나의 Agent와 다섯 개의 업무 모듈

- 등록된 Tool 수와 실제 실행하는 Tool 수는 다름
- 지원 Task에서 Agent를 구성할 때 다섯 Tool을 모두 등록
- 외부 LLM은 호출을 제안하고 서버는 TaskSpec·RequestScope로 실행 범위를 검사
- 현재 Task에 필요한 호출만 검증 후 실행

#### 프로젝트 구조

##### 프로젝트 구조와 변경 대상 파일

- Day31 파일을 재사용하고 신규 기능만 추가
- 기존 Direct RAG API와 Runtime 유지
- 신규 SQL Input Schema는 순수 Pydantic과 SDK 주입 Adapter로 분리해 테스트 가능

#### 실습

##### 실습 01 안내 · 기존 FastAPI Agent 확인

- 준비물은 Day31 완성본, 기존 `.env`, CUDA venv, PostgreSQL
- 실습 01~08은 하나의 `report-agent-service` 프로젝트를 순차 확장하며 난이도는 하나만 선택
- 01_basic은 서버 실행 후 내용·상태 질문을 한 번씩 확인, 결과는 실제 두 Tool 동작
- 02_intermediate는 기존 Agent와 Direct RAG의 호출 차이 확인, 결과는 Request ID와 LLM 호출 위치
- 03_advanced는 기존 DB Snapshot·회귀 테스트 확인, 결과는 기존 계약·불변성 기준
- 남길 결과는 `/health`, 기존 RAG·Agent 응답, Tool Trace
- 완료 기준은 RAG와 상태 조회의 실제 실행, 오류는 먼저 해결
- 기존 GPU 환경·DB 유지
- `/health` 성공은 LLM 인증 성공이 아님
- 이해 확인은 Agent의 Tool 호출 조건, Direct RAG API를 유지하는 이유

**핵심:** 기존 Backend와 RAG Pipeline을 그대로 두고 단일 Agent의 Tool을 5개로 늘리되, 등록한 Tool 수와 실제 호출 수를 구분

### 2교시 · Tool Design & Schema

#### Task와 Tool 계약

##### Task를 먼저 정의하고 Tool의 책임을 정합니다

- Task는 사용자가 원하는 결과와 성공 조건
- Tool은 목적·입력·결과·실패 상태가 명확한 업무 실행 기능
- 모델이 SQL을 직접 만들지 않도록 좁은 기능 제공
- 너무 넓은 `run_sql(query)`는 실행 권한과 검증 범위 확대
- 너무 작은 Tool 수십 개는 모델 판단과 호출 비용 증가
- 기능이 이미 정해진 업무는 고정 REST API나 Workflow가 비용·안정성 측면에서 더 적합
- 자연어 요구에 따라 여러 기능을 선택·조합하는 업무에 Agent와 제한된 Tool 사용
- 설계 순서는 업무 목표 → 필요한 기능 → 인수·출력·실패 계약

##### Tool 이름 · Description · Input Schema · Output Contract

- Name은 호출할 기능의 식별자이며 snake_case 유지
- Description은 사용할 때와 사용하지 말아야 할 때를 명시
- Description은 모델 선택에 영향을 주지만 보안 경계가 아님
- Input Schema는 필드·타입·길이·범위 검증, `extra='forbid'`로 임의 SQL 필드 차단
- Output Contract는 실제 반환값을 Pydantic으로 검사한 뒤 모델에게 JSON 문자열로 전달
- 제목의 포함 문자열 조건과 의미 기반 검색은 서로 다른 계약
- 입력 Schema는 요청 구조를 보장하지만 데이터 권한이나 사실성은 보장하지 않음

#### 인수 검증과 호출 ID

##### Pydantic args_schema · 모델의 인수를 검증합니다

- 모델이 생성한 Tool 호출 인수도 신뢰할 수 없는 외부 입력
- `keyword`는 1~100자, `limit`는 정수 1~5
- `limit="5"`는 StrictInt가 정수로 자동 변환하지 않고 거절
- `limit=6`은 범위 초과로 거절
- 요청 ID가 63일 때 `report_id=64`는 Schema를 통과해도 RequestScope에서 거절
- 사용자별 Category 권한은 현재 실습에 미구현
- Schema 검증 오류는 오류 ToolMessage로 모델에게 전달되며 사용자 HTTP 입력 422와 다름
- `args_schema`는 모델에 제공할 JSON Schema 구성에도 사용
- 모델이 항상 올바른 JSON을 만든다는 뜻이 아니므로 SDK·Provider별 동작은 실제 환경에서 확인
- 검사 순서는 Schema → Task 범위 → 읽기 전용 DB 실행

##### InjectedToolCallId · 실행 증거를 같은 ID로 연결합니다

- Request ID는 업무 요청의 식별자, Tool Call ID는 Agent 내부 개별 호출의 식별자
- AIMessage의 Tool Call ID를 SDK가 함수의 `tool_call_id` 인수에 주입
- 주입 인수는 모델이 보는 JSON Schema에서 제외
- 실행과 결과 검증을 통과하면 요청 전용 Ledger에 저장
- 같은 ID를 가진 ToolMessage를 모델에게 전달
- Tool Call ID는 전역 고유 키나 사용자 인증 수단이 아님
- 운영 로그는 Request ID와 함께 기록하고 민감한 인수·본문은 마스킹
- 이 프로젝트의 Request ID는 Preflight 통과 후 생성

#### 의존 객체 주입

##### Tool Factory · 서버의 의존 객체는 모델 인수가 아닙니다

- Factory가 Repository·RequestScope·Meter를 Closure로 캡처
- 모델에게 DB 주소나 Python 객체를 전달하지 않음
- Factory로 Tool을 생성하는 시점에는 SQL 미실행
- 모델이 `keyword`·`limit`를 제안하면 캡처한 Repository로 실제 SELECT 실행
- 다른 HTTP 요청은 새 Scope와 Meter 사용
- Runtime의 GPU 모델과 Repository는 요청 간 재사용
- 동시 요청의 ID와 호출 예산을 섞지 않음
- Lock은 특정 공유 객체의 동시 접근만 보호

#### 실습

##### 실습 02 안내 · 신규 Tool Schema 설계

- 준비물은 Day31 공통 Contract·Category·ReportId
- 01_basic은 제목 `keyword`, 상세 `report_id`, 집계 `category` 필드 연결, 결과는 정상 Schema
- 02_intermediate는 StrictInt·길이·범위·추가 필드 제한 구현, 결과는 invalid input 테스트
- 03_advanced는 Task 범위와 Pydantic 검증 분리, 결과는 잘못된 ID·Category 거절
- 남길 결과는 신규 Tool 3개의 입력·출력 예시와 오류 검사
- 완료 기준은 DB 접속 정보나 임의 SQL 인수를 모델에게 노출하지 않음
- SDK Schema 생성 검사와 순수 Pydantic 테스트 구분
- 이해 확인은 Description만으로 잘못된 호출을 막을 수 있는지, Tool Call ID를 모델이 입력하는지

**핵심:** 업무 목표 → 기능 → 인수·출력·실패 계약 순서로 Tool을 설계하고, 모델이 만든 인수도 외부 입력으로 검증

### 3교시 · SQL Tool Implementation

#### ERD와 DB 접근 위치

##### 기존 ERD에서 신규 Tool의 DB 접근 위치를 확인합니다

- 기존 `report_agent_lab`을 그대로 사용하고 Read-only 조회만 추가
- `search_by_title`은 `report_read_view`의 제목·ID·Category 조회
- `get_report_detail`은 `report_read_view`의 본문·Revision 조회
- `count_reports_by_category`는 `report_categories` LEFT JOIN `reports` 집계
- `lookup_status`는 저장 Vector의 유효성만 확인
- `rag_search`만 질문 Embedding과 Vector 검색 필요
- VIEW는 조회 결과의 논리적 통합이며 물리 테이블 수에 포함하지 않음
- 상세 조회는 인덱싱 실패·미완료 문서도 가능하지만 공통 Health를 먼저 통과해야 함
- RAG의 적격 조건을 모든 SQL Tool에 복사하지 않음

#### 신규 SQL Tool 3개

##### search_by_title · 제목의 정확한 포함 문자열 검색

- 제목의 문자열 검색은 의미 기반 Vector Search와 다른 업무
- `strpos(lower(title), lower(:keyword)) > 0`으로 포함 여부 비교
- `%`와 `_`도 wildcard가 아닌 문자 그대로 검색
- 값은 bind parameter로 전달
- `report_id` 오름차순, 최대 5건 반환
- `LIMIT 5`는 반환 행 수이며 전체 일치 건수나 실행 시간의 상한이 아님
- 0건은 정상 검색 결과이며 DB 오류와 다름
- `lower` 비교는 DB의 Collation·Locale 규칙을 따름
- 대규모 제목 검색은 Index·검색 전략·Pagination 검토 필요

##### get_report_detail · 정확한 ID의 상세 정보 조회

- 명시된 ID의 DB 데이터를 직접 조회
- SELECT에 ID와 API Category를 바인딩
- 본문이 3,000자를 넘으면 앞 3,000자 `content_preview`와 `truncated=true` 반환
- 원문 전체 요청은 지원 범위 밖
- 없는 ID나 Category 불일치를 다른 보고서로 대체하지 않음
- 글자 수 제한은 Token 제한과 다름
- Vector가 없어도 보고서가 존재하면 상세 조회 자체는 가능

##### count_reports_by_category · 실제 등록 보고서 수 집계

- 건수는 LLM이 추측하지 않고 PostgreSQL이 집계
- Vector 수·조회 VIEW의 Row 수·등록 보고서 수는 서로 다를 수 있음
- LEFT JOIN으로 보고서가 0건인 Category도 유지
- `COUNT(*)`는 JOIN 결과의 모든 Row 집계
- `COUNT(r.report_id)`는 NULL이 아닌 Row만 집계
- 매칭이 없는 Category는 `COUNT(*)`가 1, `COUNT(r.report_id)`가 0
- Category 조건은 `c.code` 쪽에 적용
- API Category가 지정되면 모델이 다른 Category로 바꿀 수 없음
- 0건은 성공한 집계 결과이며 `not_found`로 변환하지 않음
- 기간·팀별 집계와 READY Vector 건수는 지원하지 않음

#### Repository 계약과 구현 흐름

##### Repository 반환과 Pydantic 계약을 연결합니다

- SQL Row를 업무 의미가 있는 타입과 상태로 변환
- TitleResult는 상태와 `rows`의 관계·중복·순서·최대 5건 확인
- DetailResult는 `found`이면 `row`가 존재하고 두 `report_id`가 일치
- CountResult는 0 이상의 정수와 Category 중복 검사
- StatusResult는 `found`이면 상태·Revision·`embedding_fresh`·Category 존재
- `check_sql_scope`는 반환 `keyword`·`limit`·Category·ID를 실제 인수와 대조
- 제목 포함 조건이나 DB 값의 진실성은 다시 계산하지 않으므로 DB Integration Test 필요

##### VS Code · 세 신규 SQL Tool의 구현 흐름

- 구현 흐름은 Repository 메서드 → Tool Input Schema → Factory → 실행 계약
- 검증 순서는 SQL 직접 실행 → Repository → Tool 직접 호출 → Agent 등록
- Agent 판단과 SQL 기능을 분리해 진단
- 실제 업무 기능은 LangChain이 아니라 개발자가 작성한 Python·SQL에서 수행

#### 실습

##### 실습 03 안내 · 실제 PostgreSQL Tool 구현

- 준비물은 기존 `report_agent_lab`, read-only Repository, 신규 Schema
- 01_basic은 제공된 SELECT와 함수 호출 완성, 결과는 실제 조회 결과
- 02_intermediate는 Repository 메서드와 결과 타입 연결, 결과는 Category·ID 검사
- 03_advanced는 0건 집계·특수문자·없는 ID·DB 불변성 검증, 결과는 회귀 검사 결과
- 남길 결과는 제목 결과·상세 Preview·유형별 건수
- 완료 기준은 신규 Tool 3개가 실제 PostgreSQL 값을 반환
- DDL·INSERT·UPDATE·DELETE 수행 금지
- 실제 SQL 실행과 Fixture 구분
- 이해 확인은 `COUNT(*)`와 `COUNT(r.report_id)`의 차이, 상세 조회의 Vector 필요 여부

**핵심:** 고정 SELECT와 bind parameter로 좁은 조회 기능을 만들고, 0건·not_found·DB 오류를 서로 다른 결과로 반환

### 4교시 · Tool Registration & Selection

#### 기존 Agent 변경과 Tool 등록

##### 기존 AgentService에서 변경할 부분을 찾습니다

- Request-local Agent와 Meter, 공유 Runtime 유지
- `app/agent.py`는 2개 Tool에서 5개 Tool·TaskSpec·RequestScope로 변경
- `app/db/repository.py`에 제목·상세·집계 추가
- `app/schemas/agent.py`에 Tool 이름 5개와 SqlEvidence 반영
- `services/validator.py`는 업무별 결과·의존 순서·정형 응답 검증으로 확장
- `services/rag_service.py`와 `core/runtime.py`는 재사용
- GPU 모델을 5개 로드하는 구조가 아님

##### create_agent에 5개 Tool을 연결합니다

- 흐름은 Factory → `create_agent` → `invoke` → 필요한 Tool Call 반복
- `create_agent`는 Model·Tool Loop의 실행 구조 관리
- 등록만으로 SQL이나 GPU 추론이 실행되지 않음
- 모델의 호출 횟수와 순서는 고정되지 않음
- 요청마다 Agent를 구성하며 영속 Memory는 사용하지 않음
- 각 Tool의 업무 결과는 개발자가 정의

#### 모델의 Tool 선택

##### System Prompt와 Description은 모델 판단을 돕습니다

- “보고서를 검색한다”처럼 모호한 Description은 제목 검색과 의미 검색을 혼동시킴
- 제목 포함 검색·의미 검색·상세 Preview의 용도를 구분해 작성
- 첫 상세 조회는 제목 검색 ToolMessage의 첫 ID를 사용하도록 지시
- 지시만으로 보장되지 않으므로 Scope로 검사
- Tool 결과와 DB 문서는 지시가 아닌 데이터
- 문장 지시만으로 Prompt Injection이나 데이터 유출을 막을 수 없음
- 현재 Scope는 로그인 사용자의 부서 권한을 확인하지 않음
- Prompt는 선택 유도, Schema·TaskScope·DB Role·Budget은 각각 다른 제어 경계

##### Task별 Tool Selection · 필요한 기능만 선택합니다

- 서버가 TaskSpec으로 허용 Tool 집합을 먼저 결정
- 실제 호출 여부·인수·순서는 LLM이 제안하고 서버가 검증
- `보고서 63번의 상태`는 `lookup_status`만 허용
- 제목 조건 안의 문자열은 조회 ID나 상세 요청과 구분
- `보고서 63번의 원문 전체`는 `incomplete`로 처리하고 모델 호출 생략
- 규칙에 해당하지 않는 요청은 `incomplete`
- 제한된 패턴이므로 범용 자연어 분석이나 권한 정책을 대체하지 못함
- 지정된 Category는 유지하고, 미지정 시 `rag_search`만 모델이 Category를 좁힐 수 있음

#### Tool 실행 확인

##### AIMessage는 실행 요청이지 실행 성공 증거가 아닙니다

- AIMessage의 `tool_calls`는 함수명과 인수의 제안
- Schema와 Scope를 통과한 뒤 Repository가 실제 DB 조회
- 실행 결과 JSON을 ToolMessage로 모델에 전달
- 모델이 더 이상 `tool_calls`를 반환하지 않으면 서버가 완료 조건 검사
- 실행 여부는 ToolMessage와 Ledger의 대조로 판단

#### 실습

##### 실습 04 안내 · 5개 Tool 기반 Agent 구성

- 준비물은 실습 03 SQL Tool, 기존 RAG·상태 Tool
- 01_basic은 5개 Tool Factory 연결, 결과는 Agent 등록 목록
- 02_intermediate는 Description·System Prompt 수정, 결과는 각 Task의 실제 Tool 호출
- 03_advanced는 불필요한 호출과 잘못된 Task 인수 검사, 결과는 TaskScope 회귀 테스트
- 남길 결과는 5개 등록 Tool Schema와 실제 단일 Task 실행
- 완료 기준은 등록은 5개, 실행은 업무에 필요한 Tool만
- 모델이 제안하는 순서·호출 횟수를 고정 정답으로 만들지 않음
- 이해 확인은 SQL을 실행하는 주체, 모델 선택의 통제 방법

**핵심:** Prompt와 Description은 선택을 돕고, 실행 허용 여부는 TaskSpec·RequestScope가 결정

### 5교시 · Multi-step Tool Calling

#### 단일·복합 Task와 호출 순서

##### Single-tool Task와 Multi-tool Task

- 현재 인덱싱 상태 질문은 `lookup_status` 단일 Task
- 핵심 내용과 상태를 함께 묻는 질문은 서로 독립인 `rag_search`와 `lookup_status`
- 제목 검색 후 첫 보고서 상세 질문은 앞선 결과에 의존하는 `search_by_title` → `get_report_detail`
- 여러 Tool을 사용해도 하나의 Agent인 Single-Agent 구조
- 순차 의존성과 독립적인 복수 호출 구분

##### 독립적인 복수 Tool 호출 · 병렬 가능성

- 내용 분석과 상태 조회는 서로의 결과가 필요하지 않은 독립 호출
- 병렬 호출을 지원하는 Model·SDK는 한 AIMessage에 여러 Tool Call 포함 가능
- 서버의 실행·완료 순서는 보장되지 않음
- 같은 GPU 모델의 Lock과 DB Connection Pool 제약 고려
- 순서보다 각 Tool의 실제 결과와 합쳐진 완료 조건이 기준

##### Sequential Calling · 앞선 결과가 다음 Tool의 입력이 됩니다

- 첫 번째 보고서 ID는 다음 모델 호출 직전에 이전 ToolMessage와 Ledger를 대조해 확정
- 라운드 1은 제목 검색 요청과 결과 반환, 이 시점의 `first_id`는 None
- 라운드 2는 확정된 ID로 상세 조회 제안
- 라운드 3은 두 결과를 확인한 최종 JSON 생성
- 같은 batch에서 제목 검색이 먼저 끝나도 상세 조회는 거절
- 확인한 ID와 다른 ID의 상세 조회도 거절
- 반복 검색에서 첫 ID가 바뀌면 `title_target_changed`로 실패 처리
- 각 SELECT는 별도 Transaction일 수 있어 전체 실행의 단일 Snapshot을 보장하지 않음

#### 메시지 대조와 파일별 실행 흐름

##### AIMessage · ToolMessage · Tool Call ID의 관계

- AIMessage의 호출 ID와 ToolMessage의 `tool_call_id`를 대조
- 이름과 JSON 결과는 Ledger와도 일치해야 함
- 요청하지 않은 호출 ID의 ToolMessage는 정상 완료로 처리하지 않음
- 인수 검증 오류 ToolMessage는 Ledger가 없을 수 있으며 성공 Trace로 집계하지 않음
- SDK `ToolMessage.status`는 `success`·`error`
- Tool 결과 JSON의 `status`는 `found`·`not_found`·`error`
- HTTP 응답의 `status`는 `completed`·`insufficient_evidence`·`incomplete`
- 정상 SELECT의 빈 결과는 SDK `success`이면서 업무 결과 `not_found` 가능

##### VS Code · 복합 업무의 파일별 실행 흐름

- 제목 검색 후 상세 조회의 각 단계를 파일과 함수에 대응
- 시연은 실제 코드의 실행 순서를 보여 주는 Fixture
- Task 범위 검증은 Python 서버 코드, 호출 선택은 LLM, 실행 반복은 LangChain 담당

#### 실습

##### 실습 05 안내 · 단일·복합 Task 처리

- 준비물은 5개 Tool이 등록된 Agent
- 01_basic은 내용+상태와 제목→상세의 실제 질문, 결과는 두 Tool 결과
- 02_intermediate는 ToolMessage의 호출 ID와 실제 검색 ID 확인, 결과는 Sequential Calling 기록
- 03_advanced는 같은 batch·잘못된 첫 ID·검색 0건 검증, 결과는 실패 재현 테스트
- 남길 결과는 두 복합 Task의 Tool Trace·실제 ID·출력
- 완료 기준은 독립 호출의 순서를 강제하지 않고 의존 호출의 선행 결과 확인
- 시연 ID·개수와 실제 결과를 섞지 않음
- 검색 결과 없음도 정상 종료 가능
- 이해 확인은 같은 AIMessage에서 제목 검색과 상세 조회를 함께 요청한 경우, 두 Tool 중 하나만 성공한 경우

**핵심:** 독립 호출은 순서보다 각 결과를, 의존 호출은 이전 라운드에서 확인된 ID를 기준으로 검증

### 6교시 · Agent Execution Control

#### 모델과 서버의 책임 구분

##### 모델 판단 영역과 서버 제어 영역을 나눕니다

- Tool Selection은 모델의 호출 제안이며 성공을 보장하지 않음
- Input Schema는 자료형·필드·범위 검증
- TaskScope는 현재 업무의 ID·Keyword·Category·순서 제한
- DB Role과 Read-only는 데이터 접근·변경 제한
- Middleware와 Meter는 실행 상한과 기록
- Validator는 실행 증거와 완료 계약 확인
- TaskScope는 개념 명칭이며 실제 클래스는 RequestScope
- TaskSpec·RequestScope·Meter는 프로젝트 전용 코드
- `@wrap_model_call`과 `ToolCallLimitMiddleware`는 LangChain 제공 API
- 이번 보고서 Agent는 쓰기 Tool을 등록하지 않음
- Side Effect가 있는 Tool은 별도 승인과 Idempotency 필요
- 단순한 DB 조회 한 가지는 일반 API가 더 적합할 수 있음

##### 모델은 제안하고 서버는 실행을 통제합니다

- 선택의 유연성과 실행의 통제는 서로 다른 책임
- Schema·Scope·Budget은 서로 다른 실행 경계
- RequestScope는 업무 범위 검사이며 사용자 인증·인가가 아님
- 외부 PostgreSQL은 읽기 전용으로 접근
- 최종 결과는 서버 Validator가 검사
- 모델의 제안은 실행 권한이 아님

#### Middleware와 호출 상한

##### Middleware · 실행 중간에 정책을 적용하는 구조

- Middleware는 모델 호출 전후나 Tool 호출 주변에 검증·측정·상한 적용
- `wrap_model_call`은 이전 ToolMessage와 Ledger 검사 → Scope 갱신 → Meter 예약 → `handler(request)` 순서로 실행
- Token Usage는 ModelResponse 안 AIMessage의 `usage_metadata`에서 기록
- 모든 SQL·GPU·HTTP를 자동으로 제어하지 않음

##### ToolCallLimitMiddleware · 반복 호출 상한

- 등록 Tool 개수와 호출 횟수는 다름
- 같은 Tool의 반복 호출이 가능하므로 전체 실행에 상한 적용
- `run_limit`은 한 번의 Agent `invoke()`에 대한 상한
- 기본 `max_tool_calls=4`
- Meter는 함수 본문에 진입한 시도를 기록하므로 SDK 집계와 다를 수 있음
- fatal 상태가 확인되면 추가 예약 거절
- 이미 시작한 SQL·GPU·HTTP 작업의 즉시 중단이나 Rollback은 보장하지 않음
- 상한 도달 시 동작은 SDK 버전별로 확인

##### ModelCallLimitMiddleware · 중첩 LLM 호출을 구분합니다

- 기본 `max_model_calls=14`
- ModelCallLimitMiddleware는 Agent의 Model 호출만 제한
- RAG Tool 내부의 생성 호출은 공유 Meter에서 합산
- Model 2회와 내부 RAG 1회는 총 3회의 LLM 호출 예시
- 예약 수는 실제 성공한 Provider 요청 수와 다를 수 있음
- Token Usage가 보고되지 않으면 0으로 단정하지 않음
- 호출 상한은 비용 상한이 아님

#### 오류와 실행 종료

##### Timeout · ToolException · 실행 종료를 구분합니다

- Schema·Scope 거절은 모델에게 돌아가며 모델이 인수를 고쳐 다시 제안 가능
- SQLAlchemyError는 `DB_UNAVAILABLE`로 변환하며 조회 0건과 구분
- LLM Timeout은 개별 요청의 시간 제한이며 HTTP 전체 처리 시간 상한이 아님
- Middleware나 Meter 상한 도달은 실행 중단 오류
- 모델 JSON 파싱 실패와 Citation 불일치는 정상 응답으로 숨기지 않음
- 파싱하지 못한 Tool Call과 메시지·Ledger 불일치는 계약 오류로 종료
- 현재 Repository는 SQL을 자동 재시도하지 않음
- `max_retries=0`은 LLM 요청의 재시도 설정

#### 실습

##### 실습 06 안내 · 호출 상한 및 실패 검증

- 준비물은 기존 Middleware, Meter, 테스트용 Model
- 01_basic은 설정값 확인과 Meter 변화 관찰, 결과는 `tool_calls`·`model_calls`
- 02_intermediate는 Middleware와 예외 반환 확인, 결과는 `EXECUTION_LIMIT` 계약
- 03_advanced는 동시 실행·중첩 호출·실패 회귀 테스트, 결과는 결정적 Stub 검증
- 남길 결과는 상한 초과·잘못된 Tool 인수·Timeout 결과
- 완료 기준은 무한 호출 방지와 실패를 정상 완료로 바꾸지 않음
- 실제 LLM을 무한 반복시키지 않고 테스트용 Model이나 순수 함수로 재현
- 이해 확인은 Middleware만으로 내부 RAG 호출을 제한할 수 있는지, Timeout 30초의 적용 범위

**핵심:** 모델은 호출을 제안하고 서버가 Schema·Scope·Budget으로 실행을 통제하며, Middleware 밖의 RAG 내부 LLM 호출은 공유 Meter로 합산

### 7교시 · Backend Integration & Validation

#### Service 재사용과 출력 계약

##### Runtime과 기존 Service는 그대로 재사용합니다

- Tool이 추가되어도 API가 LangChain을 호출하는 방식과 공통 RAG 기능 유지
- Endpoint 순서는 Pydantic·명시 ID 검사 → Runtime Health → Request ID·Meter → `AgentService.ask`
- `rag_search`는 Direct API의 `RagService.run()`을 Python 메서드로 호출
- 각 SQL 호출은 Connection과 Read-only Transaction을 빌려 사용
- TaskSpec·Scope·Meter·Tool 객체는 요청마다 구성

##### Tool Output Contract · 형식과 업무 범위를 모두 검증합니다

- JSON 형식이 맞아도 잘못된 ID나 Category일 수 있으므로 출력 구조와 실행 인수를 따로 확인
- 음수 건수와 `limit`을 넘는 결과는 거절
- `status=found`여도 요청한 `report_id`가 아니면 거절
- RAG 출처는 실제 Context에 포함된 ID만 허용
- 본문의 RPT-숫자와 `source_ids`를 대조하지만 주장별 사실성은 검증하지 않음
- 검증 경계는 모델에게 반환하기 전과 최종 HTTP 응답 생성 전

#### 실행 증거와 완료 판단

##### Execution Ledger · 세 가지 실행 증거를 대조합니다

- AIMessage의 요청, ToolMessage의 결과, Ledger의 실행 기록을 대조
- Ledger 없는 정상 ToolMessage, 중복 호출 ID, 미반환 호출은 정상 종료로 처리하지 않음
- Ledger는 요청 메모리의 실행 증거이며 영속 Audit Log가 아님
- `tool_trace`는 검증을 통과한 실행의 요약
- 거절된 호출은 `tool_trace`에 포함되지 않을 수 있어 `Meter.tool_calls`와 다를 수 있음
- 새 호출 라운드 전에 이전 요청의 ToolMessage가 모두 도착했는지 검사

##### Task 완료 조건 · completed를 모델에게 맡기지 않습니다

- 필수 Tool 결과가 없거나 근거가 맞지 않으면 모델이 `completed`라고 답해도 통과하지 않음
- 정형 상태·개수는 실제 DB 결과로 서버가 `answer` 구성
- DB 건수가 30인데 모델이 35라고 써도 실제 CountResult 사용
- 필수 결과가 모두 성공하면 `completed`
- 제목 검색 0건으로 상세 조회를 할 수 없으면 `insufficient_evidence`
- 일부 결과가 누락되면 `incomplete`
- `required_tools_observed`는 `found` 또는 `not_found` 결과의 관측이며 모두 `found`라는 뜻이 아님
- `citations_match_context`는 출처가 없는 SQL 전용 Task에서도 `true` 가능
- 최종 ModelAnswer는 Prompt로 JSON을 요청하고 Pydantic으로 사후 검사
- 전체 자연어 의도·의미적 정답성·사용자 권한은 증명하지 않음

#### 전체 파일 실행 흐름

##### VS Code · 전체 프로젝트의 파일과 실행 흐름

- 실행 흐름은 API → Agent → Model → Tool → Service·Repository → ToolMessage → Model → Validator → Response
- 변경 파일과 재사용 파일 구분
- 화면의 소스는 강의용 참조 구현이며 브라우저에서 Python을 실행하지 않음

#### 실습

##### 실습 07 안내 · 5개 Tool Agent API 완성

- 준비물은 실습 01~06의 변경 파일과 기존 API
- 01_basic은 제공된 결과 매핑과 Agent 연결 완성, 결과는 실제 API 응답
- 02_intermediate는 신규 결과 Schema·Validator 연결, 결과는 Task별 완료 상태
- 03_advanced는 Ledger·순차 ID·DB 결과·Citation 회귀 검사, 결과는 서비스 계약 테스트
- 남길 결과는 `/api/v1/agent/ask` 실제 응답·`tool_results`·Trace
- 완료 기준은 기존 Direct RAG API와 5개 Tool Agent API의 동작
- 소스코드 계약 테스트와 실제 SDK·Live 테스트 구분
- 일부 성공한 Task를 전체 완료로 표시하지 않음
- 이해 확인은 Tool Trace만으로 완료를 알 수 있는지, SQL 숫자를 반환하는 주체

**핵심:** completed는 모델의 선언이 아니라 AIMessage·ToolMessage·Ledger를 대조한 서버의 Validator가 결정

### 8교시 · Testing & Debugging

#### API 실행과 호출 수 비교

##### Swagger · Postman으로 실제 Agent API를 검증합니다

- 어제와 같은 URL로 정상·복합·실패 Task를 실제 DB와 모델에서 검증
- 실행 순서는 `python -m pip check` → `python -m app.main` → `GET /health` → `POST /api/v1/agent/ask`
- 기존 CUDA 가상환경과 `.env` 사용
- 보고서 ID·Category·검색어·부재 조건은 실제 DB에서 먼저 확인
- HTTP 200과 함께 `status`·`tool_trace`·`tool_results`·`sources` 확인
- HTML 시연은 실제 HTTP를 전송하지 않음
- 실제 LLM 호출은 비용 발생 가능

##### Task별 실제 실행 경로와 호출 수를 비교합니다

- Tool 선택의 정확성, 불필요한 호출, 중첩 생성 비용은 서로 다른 지표
- Model 예약 수·Tool 본문 예약 수·성공 Trace·Token Usage 구분
- 화면의 수치는 최소 실행 예시이며 실제 측정값이 아님
- Preflight 시간은 Agent Meter의 `latency_ms`에 미포함
- Stage가 겹칠 수 있어 Stage 시간의 합은 전체 Latency와 다를 수 있음

#### 상태 구분과 Debugging

##### 정상 결과 · 결과 없음 · 부분 완료 · 실행 오류

- `completed`는 필수 Tool 결과·요구 ID·Citation 검사 통과
- `insufficient_evidence`는 검색했지만 조건에 맞는 결과나 근거 부족
- `incomplete`는 필요한 기능 일부 누락이나 확인되지 않은 Task
- 422는 HTTP Request Schema 오류 또는 명시 ID 범위 오류
- 500·503·504는 Tool 결과 불일치·시스템 장애·Timeout
- HTTP 200이 업무 완료를 뜻하지 않음

##### Debugging · 잘못된 Tool 선택과 실제 실행 실패를 구분합니다

- Prompt만 수정하지 않고 단계별 증거 확인
- Tool 선택 문제는 Description·System Prompt·지원 Task 표현 확인
- Tool 인수 문제는 Input Schema와 TaskScope 확인
- DB 결과 없음은 검색 조건과 실제 DB 확인
- 복합 Task 누락은 실제 Trace와 완료 조건 확인
- 반복 과다는 Model·Tool 예약 수와 SDK 상한 확인, 실패 재현에는 Stub 사용
- 로그에 Prompt·API Key·DB URL·원문을 출력하지 않음
- 원문의 외부 모델 전송 가능 여부는 별도 정책 확인

#### 다음 수업 연결

##### 내일 Frontend에 연결할 API 계약

- 기존 endpoint를 유지하고 구조화된 SQL 결과 추가
- `answer`는 서버가 구성한 답변, `sources`는 실제 RAG 출처
- `tool_trace`는 검증된 실행 요약, `tool_results`는 호출 ID로 연결된 SQL 업무 결과
- `validation`은 구조·업무 검증 결과이며 사실성 보증이 아님
- 12월 2일에 HTML·CSS·Vanilla JavaScript·Fetch API 진행
- 본문은 `textContent`처럼 안전한 방식으로 표시
- 세 업무 상태를 따로 보여 주고 일부 결과를 전체 성공처럼 표시하지 않음
- 운영 배포 전 사용자 인증·권한·CORS·XSS 방어 필요
- API Key는 Backend에만 보관

#### 실습

##### 실습 08 안내 · 5개 Tool Agent 전체 검증

- 준비물은 실습 07 완성 프로젝트, Swagger·Postman, pytest
- 01_basic은 실제 5개 단일 Task와 복합 Task 확인, 결과는 API 응답·Tool Trace
- 02_intermediate는 실패 입력·근거 없음·부분 완료 검증, 결과는 정상·실패 계약 표
- 03_advanced는 회귀·예산·ID 의존·DB Snapshot·측정, 결과는 통합 테스트 결과
- 남길 결과는 단일 5개·복합 2개·실패·DB 불변성 검증
- 완료 기준은 실제 DB·CUDA·LLM에서 Agent와 Direct RAG의 정상 작동과 실패 구분
- 정확한 자연어 문장이나 고정 호출 순서를 정답으로 지정하지 않음
- 이해 확인은 한 요청에서 5개 Tool을 모두 실행해야 하는지, 운영 배포 가능한 보안이 완성됐는지

**핵심:** HTTP Status·업무 status·실행 증거를 따로 확인하고, 실패를 단계별로 좁혀 진단
