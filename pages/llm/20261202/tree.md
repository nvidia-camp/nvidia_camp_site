# Day33 강의구조와 핵심설명 · AI Agent Service Integration

- 원자료: `Day33_20261202.html` · 2026.12.02 (수) · Day 33 · 생성형 AI·LLM 및 RAG 엔지니어링
- 범위: 표지·목차 2개, 8교시 56개 화면. 총 58개 화면
- 교시는 HTML의 Chapter 01~08에 대응하며 교시 제목은 `chapters[].name` 원문 표기
- 교시 아래 학습 주제와 ‘도입’ 묶음은 정리를 위해 붙인 편집 표현. 화면 제목은 원문 유지

## 강의 목차

```text
AI Agent Service Integration
├─ 도입
│  ├─ AI Agent Service Integration
│  └─ 목차
├─ 1교시 · AI Agent Service Architecture
│  ├─ 서비스 전체 구조와 3일 일정
│  │  ├─ 전체 지도 · 사용자의 요청부터 AI Agent 결과까지
│  │  └─ 3일간 구현한 기술을 하나의 서비스로 완성합니다
│  ├─ 논리 구조와 실행 위치
│  │  ├─ Logical Architecture · Layer는 책임을 구분합니다
│  │  └─ Deployment Architecture · 실제로 어디에서 실행될까요?
│  ├─ 변경 파일의 범위
│  │  └─ 프로젝트 폴더 구조 · 변경 파일은 4개입니다
│  └─ 실습
│     └─ 실습 01 안내 · 기존 Backend 정상 실행 확인
├─ 2교시 · Frontend & Backend Contract
│  ├─ Frontend와 Backend, Client와 Server
│  │  ├─ Frontend와 Backend의 역할을 구분합니다
│  │  └─ Client–Server · 화면을 받는 요청과 업무 요청은 다릅니다
│  ├─ HTTP 요청과 응답
│  │  ├─ HTTP Request · URL, Method, Header, Body
│  │  └─ HTTP Response · 상태 코드만으로 업무 성공을 판단하지 않습니다
│  ├─ API 방식과 Origin, 신뢰 경계
│  │  ├─ HTTP API 설계 · 일반 API와 Agent API의 선택
│  │  ├─ Browser · HTTP Server · Same-Origin
│  │  └─ Trust Boundary · 입력 검증과 접근 권한은 다릅니다
│  ├─ 기존 API 계약
│  │  └─ 기존 Agent Request와 Response 계약을 재사용합니다
│  └─ 실습
│     └─ 실습 02 안내 · API 계약 및 Context 준비
├─ 3교시 · Frontend & AI-assisted Development
│  ├─ Frontend 핵심 개념
│  │  └─ Frontend 핵심 개념 · AI Tool이 만든 코드를 어디서 확인할까요?
│  ├─ 요구사항과 AI-assisted Development
│  │  ├─ 요구사항을 먼저 정의해야 AI가 원하는 UI를 만듭니다
│  │  └─ AI-assisted Development · AI에 맡길 일과 직접 할 일
│  ├─ API Contract와 팀 개발
│  │  ├─ API Contract · 팀이 동시에 개발할 수 있는 이유
│  │  └─ 하나의 API 계약으로 두 개발 영역을 연결합니다
│  ├─ AI Tool에 줄 Context
│  │  └─ AI Tool에 제공할 Context와 Prompt
│  └─ 실습
│     └─ 실습 03 안내 · 요구사항 및 AI Prompt 작성
├─ 4교시 · AI Tool · Code Generation & Integration
│  ├─ 생성과 연동 구성
│  │  ├─ AI Tool로 Frontend를 생성하고 변경 파일을 확인합니다
│  │  └─ Frontend 연동 방식 · 배포 구성에 따라 달라집니다
│  ├─ 정적 파일 제공과 페이지 로딩
│  │  ├─ 생성 코드 검토 · FastAPI에서 UI를 어떻게 제공할까요?
│  │  └─ 페이지 로딩 Sequence · AI는 언제 실행되기 시작할까요?
│  ├─ Fetch와 응답 방식
│  │  ├─ 생성 코드 검토 · 실제 API를 호출하는 Fetch API
│  │  └─ Request–Response와 Streaming · 언제 다른 구조가 필요한가?
│  ├─ Network 확인
│  │  └─ Browser Network · 실제 요청을 확인합니다
│  └─ 실습
│     └─ 실습 04 안내 · AI Tool로 UI 생성 및 실제 API 연결
├─ 5교시 · Code Review & Error Handling
│  ├─ 변경 검토
│  │  ├─ Code Review · AI가 변경한 내용을 직접 검토합니다
│  │  └─ Code Review · 파일 목록이 아니라 실제 Diff를 검토합니다
│  ├─ UI State와 비동기
│  │  ├─ 생성 코드의 UI State를 검토합니다
│  │  └─ Asynchronous UI · 기다리는 동안 Browser가 할 수 있는 일
│  ├─ 오류 위치와 수정 요청
│  │  ├─ Failure Boundary · Frontend 오류인가 Backend 오류인가?
│  │  └─ 생성 코드 오류를 재현하고 AI에게 정확히 수정 요청합니다
│  └─ 실습
│     └─ 실습 05 안내 · 생성 코드 검토 및 오류 수정
├─ 6교시 · Agent Result Visualization
│  ├─ 답변·출처·실행 기록 표시
│  │  └─ Agent 답변·Sources·Tool Trace가 실제 응답과 일치하는지 확인합니다
│  ├─ JSON에서 DOM으로
│  │  ├─ Data Mapping · Backend 결과를 화면으로 옮기는 과정
│  │  ├─ SQL Tool Results · AI가 올바른 필드를 사용하는지 확인합니다
│  │  └─ Execution Trace · 화면의 진행 표시와 서버의 실행 증거
│  ├─ 참조 UI 시연
│  │  └─ 참조 UI 시연 · 실제 코드로 정상·실패 결과를 비교합니다
│  └─ 실습
│     └─ 실습 06 안내 · 실제 응답 표시 확인 및 개선
├─ 7교시 · End-to-End Integration & Debugging
│  ├─ 파일과 전체 실행 순서
│  │  ├─ VS Code · 전체 프로젝트 파일과 실행 흐름
│  │  ├─ Sequence Diagram · 의미 검색 업무의 전체 실행 순서
│  │  ├─ Sequence Diagram · 선행 조회에 의존하는 복합 업무
│  │  └─ 버튼 클릭부터 결과 표시까지 · 실제 함수 호출
│  ├─ Fixture와 Live
│  │  ├─ Fixture와 Live · 생성 코드의 실제 연동을 확인합니다
│  │  └─ 같은 화면, 서로 다른 실행 경로 · Fixture vs Live
│  ├─ Debugging
│  │  └─ Debugging · 오류를 재현하고 AI에게 최소 수정 요청
│  └─ 실습
│     └─ 실습 07 안내 · End-to-End 연결 및 Debugging
└─ 8교시 · Testing & Project Readiness
   ├─ 테스트 계획과 범위
   │  ├─ End-to-End 테스트 · 실제 업무와 실패 사례
   │  └─ Testing Architecture · 화면 검증과 실제 업무 검증을 분리합니다
   ├─ 회귀 검증
   │  └─ 기존 API·DB·실행 기록을 다시 검증합니다
   ├─ 팀 프로젝트 준비
   │  └─ 팀 프로젝트 준비 · 서비스 완성 기준
   └─ 실습
      └─ 실습 08 안내 · 최종 서비스 검증 및 제출
```

## 핵심 설명

### 도입

##### AI Agent Service Integration

- 기존 FastAPI·LangChain Agent에 Browser 화면을 연결해 서비스로 완성하는 Day33 표지

##### 목차

- 전체 구조 → API 계약 → 요구사항·Prompt → 코드 생성·연결 → 코드 검토·오류 → 결과 표시 → End-to-End → 최종 검증 순서의 8개 Chapter 구성
- 이론 125분, 실습 125분
- 오후는 개인별 통합 구현과 검증

### 1교시 · AI Agent Service Architecture

#### 서비스 전체 구조와 3일 일정

##### 전체 지도 · 사용자의 요청부터 AI Agent 결과까지

- 기존 AI 서비스의 배치를 유지하고 Browser UI와 정적 파일 제공만 추가
- 전체 지도는 논리 구조이며 DB·외부 LLM 연계와 Browser 실행을 구분
- AI Core·Backend는 직접 이해하고 검증
- Frontend는 AI Tool에 구현을 요청하고 API 계약과 실행 결과는 개발자가 확인

##### 3일간 구현한 기술을 하나의 서비스로 완성합니다

- 11/30 Day31은 FastAPI + Direct RAG + 2 Tools
- 12/01 Day32는 5개 Tool과 TaskSpec·RequestScope·Validator
- 12/02 Day33은 AI Tool로 만든 Vanilla JS UI를 기존 API에 연결
- 12/03은 업무 분담·API 계약·GitLab 중심의 팀 프로젝트 준비
- Runtime·RAG Service·기존 API는 그대로 재사용
- 단순 상태 조회 버튼은 일반 REST API가 더 적합할 수 있음

#### 논리 구조와 실행 위치

##### Logical Architecture · Layer는 책임을 구분합니다

- Layer는 Presentation·API·Service·AI/Tool·Data Access로 책임을 나눈 구분
- 버튼 배치 변경은 Presentation만 수정하고 기존 API·Agent 유지
- Reranker 교체는 AI/RAG만 수정하고 Service 입출력 유지
- 테이블 이름 변경은 Repository만 수정하고 Tool 결과와 HTTP 계약 유지
- 모든 요청이 모든 Layer를 한 방향으로 통과하는 규칙은 아님

##### Deployment Architecture · 실제로 어디에서 실행될까요?

- 배포 구조는 프로그램·장치·외부 서비스가 실행되는 위치
- Browser·Python(Uvicorn)·PostgreSQL은 서로 다른 프로세스, Chat Model은 외부 서비스
- GPU는 Python이 사용하는 연산 장치
- API Key는 Backend에만 보관
- 현재는 로컬 단일 Uvicorn Worker
- Runtime은 프로세스 내 객체라 Worker를 늘리면 GPU 모델이 중복 로드될 수 있음
- 서버를 분리하면 네트워크 지연·접근 권한·TLS를 함께 설계

#### 변경 파일의 범위

##### 프로젝트 폴더 구조 · 변경 파일은 4개입니다

- 신규 파일은 `app/static`의 HTML·CSS·JS 3개
- 수정 파일은 `app/main.py`의 정적 파일 제공 부분 1개
- API·Agent·Tool·RAG·DB 로직은 Day32 그대로 재사용
- 새 DB·Vector 저장·React·npm·Docker·LangGraph·MCP는 도입하지 않음

#### 실습

##### 실습 01 안내 · 기존 Backend 정상 실행 확인

- 준비물은 D32 완성 프로젝트, 기존 CUDA venv, `.env`, `report_agent_lab`
- 01_basic은 서버 실행·`/health`·대표 Agent 요청, 확인은 실제 Tool 결과
- 02_intermediate는 Direct RAG와 Agent의 실제 응답 비교, 확인은 Source와 Trace의 차이
- 03_advanced는 기존 pytest와 DB Snapshot 기록, 확인은 회귀 기준
- 남길 결과는 기존 API 실행 기록과 기준 Commit 또는 백업
- 완료 기준은 기존 서비스의 정상 확인과 변경 전 기준점
- `/health`는 실제 LLM 인증·추론 성공이 아님
- 기준점은 AI가 추가한 코드의 문제와 기존 오류를 구분하는 근거

**핵심:** 논리적 책임과 실제 실행 위치를 나눠 보고, 변경은 static 3개와 `main.py`로 제한

### 2교시 · Frontend & Backend Contract

#### Frontend와 Backend, Client와 Server

##### Frontend와 Backend의 역할을 구분합니다

- UI는 사용자와 서비스 사이의 인터페이스
- Frontend는 입력·이벤트, 요청 전송, 응답 표시 담당
- Backend는 입력 검증, Tool 실행, 실제 조회·추론, 출력 검증 담당
- Python·CUDA 연산과 SQL·외부 LLM 호출은 Backend의 몫
- DB 비밀번호와 SQL은 Browser에 제공하지 않음

##### Client–Server · 화면을 받는 요청과 업무 요청은 다릅니다

- Browser는 HTTP Client, FastAPI는 요청을 처리하는 Application
- 주소창 접속은 `GET /`, 응답은 `FileResponse(index.html)`
- CSS·JS는 `GET /static/...`, 응답은 StaticFiles
- 전송 버튼은 `POST /api/v1/agent/ask`, 실행은 API → AgentService
- 응답 표시는 기본적으로 추가 요청 없이 `renderResult`와 DOM이 처리
- UI 로딩 성공은 Agent 실행 성공이 아님

#### HTTP 요청과 응답

##### HTTP Request · URL, Method, Header, Body

- 요청은 URL·Method·Header·Body의 4요소
- Port가 다르면 연결 실패 또는 다른 서버의 응답
- Method가 GET이면 404·405 가능
- Body를 `JSON.stringify`하지 않으면 입력 오류 또는 다른 본문으로 해석
- `category_code=""`는 422, 전체는 `null`

##### HTTP Response · 상태 코드만으로 업무 성공을 판단하지 않습니다

- HTTP 상태, 응답 형식, 업무 상태는 서로 다른 검사 대상
- 200 + `completed`는 완료와 실제 결과
- 200 + `incomplete`도 정상 HTTP 응답이며 화면은 미완료
- 422는 입력 오류
- 503은 JSON 또는 Proxy HTML Body가 올 수 있고, JSON 파싱에 실패해도 HTTP 상태는 유지

#### API 방식과 Origin, 신뢰 경계

##### HTTP API 설계 · 일반 API와 Agent API의 선택

- REST는 Resource와 표준 HTTP 의미 중심의 Architecture Style
- 현재 `/ask`는 업무 실행을 요청하는 Action형 JSON API
- 정해진 ID의 상태는 일반 조회 API
- 검색·생성 경로가 고정된 질문은 Direct RAG API
- 업무에 따라 Tool을 조합하는 질문은 Agent API

##### Browser · HTTP Server · Same-Origin

- Origin은 scheme·host·port의 조합
- 오늘의 UI와 API는 같은 Origin
- `http://localhost:8000`과 `http://127.0.0.1:8000`은 host가 달라 다른 Origin
- Path만 다르면 같은 Origin
- `file://`로 열지 않고 `http://127.0.0.1:8000/`로 접속
- 다른 Origin의 `application/json` POST는 일반적으로 OPTIONS Preflight와 CORS 응답 헤더 필요
- CORS는 Browser의 교차 Origin 접근 정책이며 인증·인가가 아님
- Postman 성공은 Browser 요청 성공을 보장하지 않음

##### Trust Boundary · 입력 검증과 접근 권한은 다릅니다

- Browser 입력·LLM 출력·문서 본문은 모두 신뢰하지 않는 입력
- 업무 범위와 결과는 서버가 검사
- 버튼을 숨겨도 API 직접 호출 가능
- Same-Origin과 RequestScope는 인증·인가를 대신하지 않음

#### 기존 API 계약

##### 기존 Agent Request와 Response 계약을 재사용합니다

- UI는 기존 AskRequest·AskResponse에 맞춰 데이터를 전달
- 질문은 공백 제거 후 5~1,000자, 전체 Category는 `null`
- 응답 필드는 `status`·`answer`·`sources`·`tool_trace`·`tool_results`·`validation`·`request_id`·`latency_ms`
- `response_model=AskResponse`는 응답 구조 검증이며 업무 성공·Citation은 Validator가 검증
- `report_id`는 PostgreSQL bigint 범위, JavaScript Number의 안전 정수 상한은 2^53−1
- `Number.isSafeInteger` 거절은 정밀도 복원이 아니라 표시 차단
- 422·503·504·500은 원인이 다르고, 업무 `status`는 HTTP 상태와 별개
- 화면 편의를 위해 Backend 응답 구조를 바꾸지 않음

#### 실습

##### 실습 02 안내 · API 계약 및 Context 준비

- 준비물은 기존 `/docs`, AskRequest·AskResponse, 교육용 JSON
- 01_basic은 `question`·`category_code`·응답 필드 확인, 기준은 전체 Category=null
- 02_intermediate는 HTTP와 업무 `status` 구분, SQL Tool별 `data` 비교
- 03_advanced는 계약 변경·큰 정수·누락 필드의 검증 기준 작성
- 남길 결과는 공유 가능한 API 계약과 가상 응답 자료
- 완료 기준은 URL·입력·출력·실패 계약을 바꾸지 않고 설명
- 실제 보고서 본문과 비밀 정보는 AI Tool에 제공하지 않음
- SQL 업무의 `sources=[]`는 오류가 아니며 결과는 `tool_results`로 확인

**핵심:** HTTP 상태·응답 형식·업무 상태를 따로 검사하고, 기존 API 계약을 그대로 재사용

### 3교시 · Frontend & AI-assisted Development

#### Frontend 핵심 개념

##### Frontend 핵심 개념 · AI Tool이 만든 코드를 어디서 확인할까요?

- HTML은 구조, CSS는 표현, JavaScript는 동작
- DOM은 화면 변경, Fetch API는 Backend 호출
- `label`의 `for`와 입력 요소의 `id` 연결
- `event.preventDefault()`는 기본 폼 제출과 페이지 이동 차단
- `defer` script는 DOM 파싱 후 DOMContentLoaded 전에 실행
- `await`는 해당 async 함수의 이어지는 실행만 대기, 긴 동기 연산은 Main Thread를 막을 수 있음
- `textContent`는 HTML로 파싱하지 않으며 모든 XSS를 해결하는 Sanitizer는 아님
- 문법 암기가 아니라 생성 코드에서 역할과 API 연결 위치를 찾는 것이 목표

#### 요구사항과 AI-assisted Development

##### 요구사항을 먼저 정의해야 AI가 원하는 UI를 만듭니다

- 화면·기술·API·변경 범위·완료 기준을 구체적으로 전달
- 화면은 질문 1개·Category·전송·상태·결과
- 기술은 HTML·CSS·Vanilla JavaScript만
- API는 `POST /api/v1/agent/ask`와 기존 JSON 계약
- 변경은 static 3개와 `main.py`의 정적 파일 제공만
- 완료는 화면 표시가 아니라 실제 응답·출처·Tool 결과·실패 처리·회귀 확인

##### AI-assisted Development · AI에 맡길 일과 직접 할 일

- Workflow는 요구사항 → Context → Code Generation → Code Review → Integration Test
- 실패하면 재현 조건을 붙여 최소 수정 요청
- 요구사항·API 계약·변경 검토·실제 검증의 책임은 개발자
- 개발 보조 AI Tool과 운영 중인 LangChain Agent는 다른 역할
- React나 새 API 제안은 완성도와 관계없이 승인하지 않음

#### API Contract와 팀 개발

##### API Contract · 팀이 동시에 개발할 수 있는 이유

- UI와 AI Core 담당자가 같은 계약으로 독립 개발하고 통합 시점에 검증
- 합의 대상은 입력·출력·실패·변경 관리
- API 필드 변경 전 합의와 회귀 검사
- Fixture는 계약과 UI 검증용이며 실제 RAG·SQL·LLM 성공 증거가 아님

##### 하나의 API 계약으로 두 개발 영역을 연결합니다

- Frontend는 Fixture로 UI부터, Backend는 API·Tool·DB부터 검증
- Integration Test에서 UI·응답·Tool·DB 결과 대조

#### AI Tool에 줄 Context

##### AI Tool에 제공할 Context와 Prompt

- 제공 자료는 폴더 구조와 허용 파일, Schema, 가상 정상·미완료·오류 JSON, 완료 기준과 실행 방법
- `.env`·API Key·DB URL·실제 보고서 본문·개인정보·운영 로그는 전달 금지
- IDE 도구의 파일 접근과 Terminal 실행 권한 확인
- 파일을 직접 수정할 수 없는 AI Tool이면 제안 코드를 허용된 파일에 직접 적용

#### 실습

##### 실습 03 안내 · 요구사항 및 AI Prompt 작성

- 준비물은 파일 구조, API 계약, Prompt와 Context
- 01_basic은 제공된 Prompt로 필요한 화면 정리, 기준은 허용 파일 4개
- 02_intermediate는 UI 요구사항과 정상·실패 표시 기준 보완, 기준은 필수 기능 Checklist
- 03_advanced는 API 계약·민감정보·변경 범위·Acceptance Criteria 직접 명시, 기준은 AI 구현 계획 검토
- 남길 결과는 요구사항 명세, AI 요청문, 예상 변경 파일
- 완료 기준은 구체적인 요구사항과 기존 계약 보존
- 이 단계는 실제 API 호출 없이 계획만 확인
- AI가 Backend를 새로 작성하지 않음

**핵심:** 문법보다 요구사항·변경 범위·Acceptance Criteria를 먼저 정하고, 비밀 없는 Context만 AI Tool에 전달

### 4교시 · AI Tool · Code Generation & Integration

#### 생성과 연동 구성

##### AI Tool로 Frontend를 생성하고 변경 파일을 확인합니다

- 계획 확인 → 코드 생성 → 변경 검토 순서
- 계획 단계에서 수정 파일과 구현 방법을 먼저 요청
- 생성 범위는 static 3개와 `main.py`의 정적 파일 제공
- 기존 API·Agent·Tool·DB 코드가 바뀌면 되돌림
- AI의 설명이 아니라 실제 Diff 확인
- 작업 전 백업 또는 Git Commit으로 기준점 확보
- 유료 호출과 패키지 설치는 자동 허용하지 않음

##### Frontend 연동 방식 · 배포 구성에 따라 달라집니다

- A 단일 서버는 단순하지만 UI·API 배포가 결합
- B 분리 Origin은 독립 배포가 가능하고 CORS와 환경별 API URL 필요
- C Reverse Proxy는 공개 Origin을 통일하고 경로·TLS·Timeout 설정 관리 필요
- Origin은 Browser가 보는 URL 기준
- 오늘은 A만 구현

#### 정적 파일 제공과 페이지 로딩

##### 생성 코드 검토 · FastAPI에서 UI를 어떻게 제공할까요?

- `GET /`는 FileResponse로 `index.html`, `/static`은 StaticFiles
- 정적 디렉터리는 `app/static`만 지정, 프로젝트 전체를 mount하면 `.env`·소스 노출 가능
- `Path(__file__).resolve().parent` 기준이라 Terminal 위치와 무관
- 기존 Router와 Lifespan 유지
- 정적 파일의 200은 GPU·LLM 준비를 뜻하지 않음

##### 페이지 로딩 Sequence · AI는 언제 실행되기 시작할까요?

- `GET /` → index.html → CSS·JS 요청 → 이벤트 등록 순서
- Agent는 전송 POST 이후에 시작
- 정적 파일 제공, `/health`, 실제 POST는 별개의 확인 단계

#### Fetch와 응답 방식

##### 생성 코드 검토 · 실제 API를 호출하는 Fetch API

- 상대 URL·Method·`Content-Type`·JSON Body를 `app.js`에서 확인
- `JSON.stringify`는 문자열 변환이며 HTTP 요청은 `fetch` 호출에서 발생
- 4xx·5xx 응답에서도 fetch의 Promise는 이행될 수 있음
- `response.ok`는 200~299
- 네트워크·CORS 실패는 Promise 거절
- `response.json()`은 Body 읽기와 JSON Parsing 양쪽에서 실패 가능
- HTTP 오류에서 JSON Parsing이 실패해도 실제 Status 표시
- 현재 fetch에는 Client Timeout이 없음
- AbortController로 대기를 멈춰도 서버의 GPU·LLM 작업이 자동 취소되지 않음
- API Key는 서버 `.env`에서만 관리

##### Request–Response와 Streaming · 언제 다른 구조가 필요한가?

- 오늘은 검증된 전체 JSON을 한 번에 받는 일반 HTTP
- HTTP Streaming·SSE는 생성 중 진행 표시, 중간 이벤트는 최종 검증이 아님
- WebSocket은 상호작용이 많은 서비스, 연결 관리·권한·재연결 필요
- Streaming 도입 시 중간 출력과 검증된 결과를 구분하는 새 계약 필요

#### Network 확인

##### Browser Network · 실제 요청을 확인합니다

- DevTools → Network → Fetch/XHR → `agent/ask` 선택
- Headers는 URL·Method·Status, Payload는 `question`·`category_code`, Response는 실제 JSON
- JavaScript 오류는 Console에서 확인
- 강의 화면은 Fixture이며 실제 요청은 Live 서버에서 검사

#### 실습

##### 실습 04 안내 · AI Tool로 UI 생성 및 실제 API 연결

- 준비물은 승인된 Prompt·Context, Day32 프로젝트 복사본
- 01_basic은 제공된 Prompt로 UI 생성·서버 실행, 확인은 실제 요청 1건
- 02_intermediate는 상대 URL·JSON Body·`response.ok` 확인, 확인은 정상 응답과 상태 구분
- 03_advanced는 변경 파일·정적 경로·HTTP 계약·기본 실패 검사, 확인은 실제 API와 Fixture 구분
- 남길 결과는 신규 static 3개, `main.py` 최소 변경, 실제 Network 요청·응답
- 완료 기준은 같은 Origin의 UI가 실제 Agent API를 호출하고 결과를 수신
- AI의 설치·실행 명령 검토, 유료 호출은 승인한 테스트만

**핵심:** 계획을 먼저 승인하고, 정적 파일의 200과 실제 `POST /api/v1/agent/ask`의 결과를 구분

### 5교시 · Code Review & Error Handling

#### 변경 검토

##### Code Review · AI가 변경한 내용을 직접 검토합니다

- 허용은 static 3개와 StaticFiles·FileResponse 추가
- React·npm·외부 CDN 추가, 기존 Router·예외 처리기 제거, 응답 필드 변경은 잘못된 생성
- `setTimeout`과 고정 JSON만 표시하면 실제 동작이 아님
- API Key 삽입과 `innerHTML` 원문 전달 금지
- Git 사용 시 `git status --short`, `git diff -- app/main.py`, `git diff --stat`
- Git 미사용 시 VS Code Compare로 원본과 대조
- 참조 코드와 줄 단위로 같을 필요는 없고 계약·결과·안전성·변경 범위가 기준

##### Code Review · 파일 목록이 아니라 실제 Diff를 검토합니다

- 파일 목록이 아니라 실제 Diff 검토
- `app/static/app.js` 추가는 허용
- requirements에 npm·React 추가는 기술 제약 위반으로 반려
- `validator.py`의 검증 제거는 업무 계약 훼손으로 반려
- 항상 고정 JSON 반환은 실제 서비스가 아니므로 반려

#### UI State와 비동기

##### 생성 코드의 UI State를 검토합니다

- 대기·처리 중·완료·근거 부족·미완료·오류를 구분
- `completed`가 아니면 `sources`는 비고, `incomplete`에는 검증된 SQL `tool_results`가 남을 수 있음
- 단일 제목 검색의 `not_found`는 `required_tools_observed=true`이면서 `insufficient_evidence` 가능
- 제목 → 상세에서 제목 결과가 없으면 `required_tools_observed=false`이면서 `insufficient_evidence` 가능
- `pending`과 `disabled`는 현재 페이지의 중복 submit만 차단
- 다른 탭·클라이언트의 중복은 서버의 Idempotency·동시성 제어 영역
- `finally`에서 입력 복구
- UI State는 Agent Memory나 LangGraph State가 아님

##### Asynchronous UI · 기다리는 동안 Browser가 할 수 있는 일

- Frontend의 async/await와 Backend의 동시 실행은 다른 개념
- 대기 중에도 Event Loop는 다른 이벤트 처리 가능
- 탭을 닫아도 시작된 SQL·GPU·LLM 호출이 자동 취소된다고 볼 수 없음

#### 오류 위치와 수정 요청

##### Failure Boundary · Frontend 오류인가 Backend 오류인가?

- 버튼 무반응은 Console의 이벤트 등록
- 422는 Request Payload와 Schema
- 503·504는 `error.code`와 Backend 로그
- 200인데 결과 없음은 업무 `status`·Tool Trace·실제 JSON
- JSON은 정상인데 화면만 틀리면 `renderResult`와 DOM
- AI Tool에는 원본 비밀·로그 대신 안전한 오류 정보와 최소 수정 범위 전달

##### 생성 코드 오류를 재현하고 AI에게 정확히 수정 요청합니다

- HTTP 상태·Network·JSON 계약을 확인한 뒤 원인에 맞는 최소 변경 요청
- UI에는 허용된 `error.code`와 고정 안내만 표시
- traceback·API Key·DB URL·응답 HTML은 표시하지 않음
- `checkResponse()`와 `checkSqlData()`는 표시할 필드의 자료형·구조·안전 정수 검사
- 필드가 빠진 응답을 정상 완료로 먼저 표시하지 않음
- 네트워크 오류는 서버 미수신을 보장하지 않아 자동 재시도하지 않음

#### 실습

##### 실습 05 안내 · 생성 코드 검토 및 오류 수정

- 준비물은 생성 코드, Day32 기준점, 실패 Fixture
- 01_basic은 버튼 잠금·실패 후 복구 확인과 AI 수정 요청, 확인은 이전 결과가 남지 않음
- 02_intermediate는 422·503·504·Network·JSON 오류 구분, 확인은 실패별 화면과 재현 정보
- 03_advanced는 필드 누락·안전 정수·중복 제출·XSS·HTTP HTML 오류 검증, 확인은 수정 전후 회귀 결과
- 남길 결과는 Diff 검토표, 민감정보를 제거한 재현 로그, 수정 요청과 재검증
- 완료 기준은 정상·실패 구분, 입력 복구, 기존 Backend 무변경
- 실패는 Fixture로 재현하고 실제 API 반복 호출은 추가하지 않음

**핵심:** AI의 완료 선언 대신 실제 Diff를 보고, 오류 위치를 좁힌 뒤 최소 수정만 요청

### 6교시 · Agent Result Visualization

#### 답변·출처·실행 기록 표시

##### Agent 답변·Sources·Tool Trace가 실제 응답과 일치하는지 확인합니다

- `answer`는 `textContent`로 줄바꿈을 유지해 표시
- Sources는 현재 RAG 답변의 출처 목록이며 SQL 업무에서는 비어 있을 수 있음
- Source ID와 제목은 식별 정보이며 보고서 다운로드 URL이 아님
- `ToolMessage.status`와 `tool_trace.status`는 다른 값
- Trace의 배열 순서를 병렬 실행 순서로 단정하지 않음
- Citation ID 일치는 답변의 Faithfulness 전체를 보장하지 않음

#### JSON에서 DOM으로

##### Data Mapping · Backend 결과를 화면으로 옮기는 과정

- `answer`는 `textContent`, `sources`는 Source Table, `tool_trace`는 Tool·Status·Call ID
- `tool_results`는 Tool별 Table과 Preview, `validation`은 Boolean 그대로 표시
- 표시용 변환은 Frontend 책임, 업무 결과와 검증은 Backend 책임

##### SQL Tool Results · AI가 올바른 필드를 사용하는지 확인합니다

- `tool` 이름에 따라 `data` 구조가 다르고 `answer` 문자열을 다시 파싱하지 않음
- 제목 검색 `rows`는 최대 5건이며 전체 건수가 아님
- 상세는 단일 `row`, Preview는 최대 3,000자이며 `truncated`로 잘림 구분
- 집계 `rows`는 `category_code`·`report_count`, 0건도 정상 결과
- `value ?? "—"`는 null·undefined만 대체하고 0과 false는 보존
- RAG 결과는 `tool_results`에 들어가지 않고 answer·sources·trace로 표시

##### Execution Trace · 화면의 진행 표시와 서버의 실행 증거

- 실행한 Tool, 확인된 업무 결과, 최종 업무 상태를 구분
- RAG 근거가 없어도 확인된 상태 값은 부분 결과로 표시
- 가짜 진행률이나 성공 표시를 만들지 않음
- `tool_trace`는 검증된 실행 요약이며 모든 거절·병렬 실행의 시간 순서를 담지 않음

#### 참조 UI 시연

##### 참조 UI 시연 · 실제 코드로 정상·실패 결과를 비교합니다

- 21개 가상 응답으로 결과 표시와 오류 처리 확인
- 질문이나 Category를 바꿔도 선택한 Fixture 응답은 그대로
- 실제 업무 검증은 Live 서버에서 수행

#### 실습

##### 실습 06 안내 · 실제 응답 표시 확인 및 개선

- 준비물은 기존 AskResponse, 21개 교육용 UI Fixture, 생성 UI
- 01_basic은 답변·출처·Trace·SQL 결과 표시 확인, 기준은 필수 UI 항목
- 02_intermediate는 SQL Tool 4종·빈 결과·부분 결과·0과 false 검사, 기준은 Tool별 정확한 필드
- 03_advanced는 누락 필드·큰 정수·HTML 문자·순차 호출 결과 검사, 기준은 잘못된 응답 차단과 안전한 출력
- 남길 결과는 답변·Sources·Trace·SQL 결과 검증 기록
- 완료 기준은 화면과 실제 응답 데이터의 일치
- Fixture 화면을 실제 DB·LLM 결과로 기록하지 않음
- 0건 집계는 실패가 아닌 정상 수치

**핵심:** 화면은 서버가 검증한 필드를 그대로 옮기고, 진행 표시와 실행 증거를 구분

### 7교시 · End-to-End Integration & Debugging

#### 파일과 전체 실행 순서

##### VS Code · 전체 프로젝트 파일과 실행 흐름

- 34개 파일은 검수된 참조 구현
- 수강생은 AI Tool로 구현한 코드를 먼저 검증하고 필요할 때 참조 구현과 비교
- API·Agent·Tool·Validator의 기존 연결 유지

##### Sequence Diagram · 의미 검색 업무의 전체 실행 순서

- Agent 판단용 Model 호출과 RAG 내부 생성 Model 호출은 다른 단계
- 예시는 Agent 판단 2회(초기·최종), RAG 생성은 근거가 있을 때 1회
- RAG 생성도 같은 Meter의 중첩 모델 호출
- 실제 호출 횟수·순서·종료 상태는 달라질 수 있음

##### Sequence Diagram · 선행 조회에 의존하는 복합 업무

- 제목 검색의 실제 첫 ID를 확인한 뒤 상세 조회
- 검색 결과가 비면 상세 조회를 임의로 진행하지 않음
- 반복 검색에서 첫 ID가 바뀌면 기존 대상과 혼합하지 않음
- 의존 호출은 선행 ToolMessage·Ledger 검증 필요
- 현재 UI는 최종 응답만 수신

##### 버튼 클릭부터 결과 표시까지 · 실제 함수 호출

- 입력 `index.html` → HTTP `app.js` → API → Agent → Tool → Validator → JSON → UI 순서
- 각 단계의 파일과 입출력 연결
- Frontend는 서버 결과를 받기 전까지 실제 Tool 선택을 알 수 없음

#### Fixture와 Live

##### Fixture와 Live · 생성 코드의 실제 연동을 확인합니다

- Fixture는 fetch를 고정 Response로 대체, GPU·DB·LLM 호출 없음
- Live는 Uvicorn의 `GET /` 접속 후 `app.js`가 FastAPI를 실제 호출
- Live 확인 대상은 서버 로그와 DB 결과의 Agent·Tool·SQL·GPU·LLM·Validator 실행
- 대표 업무 7개는 의미 검색·상태·제목·상세·집계·제목→상세·내용+상태
- 기존 CUDA venv와 `.env` 사용, 새 DB·재인덱싱·torch 강제 재설치 금지

##### 같은 화면, 서로 다른 실행 경로 · Fixture vs Live

- 같은 UI 코드라도 실행 경로가 다름
- Live 성공은 HTTP·Tool·DB·출처·업무 상태 대조로 확인

#### Debugging

##### Debugging · 오류를 재현하고 AI에게 최소 수정 요청

- Network → Console → Backend 로그 → 실제 Tool/DB 계약 순서로 확인
- 현재 Error Envelope에는 `request_id`가 없음
- Browser 시간은 fetch 시작 직전부터 JSON Parsing·UI 검사까지
- 서버 Meter는 Preflight 이후 업무 구간
- 두 값의 차이를 네트워크 시간으로 단정하지 않음
- 기존 계약을 유지하므로 새 Correlation ID 정책은 구현하지 않음

#### 실습

##### 실습 07 안내 · End-to-End 연결 및 Debugging

- 준비물은 생성한 UI, 기존 FastAPI·Agent·GPU·DB·LLM
- 01_basic은 실제 RAG·SQL 질문을 화면에서 실행, 확인은 실제 답변·출처·DB 결과
- 02_intermediate는 독립 복합 업무와 제목→상세 Sequential Calling 검증, 확인은 선행 ID와 결과 일치
- 03_advanced는 API 결과·DOM·Tool 실행·DB 결과 대조와 오류 수정, 확인은 결함 재현과 최소 수정 기록
- 남길 결과는 Browser·Network·서버 로그 대조 기록
- 완료 기준은 Browser에서 실제 Agent가 실행되고 검증된 결과가 표시
- 모델 응답이 기대와 다르면 성공으로 강제하지 않음
- 고정 JSON의 정상 표시는 완료가 아님

**핵심:** 같은 화면이라도 Fixture와 Live를 구분하고, 실제 HTTP·Tool·DB 결과로 연결을 확인

### 8교시 · Testing & Project Readiness

#### 테스트 계획과 범위

##### End-to-End 테스트 · 실제 업무와 실패 사례

- T01~T05는 단일 업무, T06은 제목 → 상세, T07은 내용 + 상태
- T08은 없는 ID·Keyword의 실제 `not_found` → `insufficient_evidence`
- T09는 잘못된 입력의 422, UI에서 막은 입력은 HTTP 요청 없음
- T10은 `incomplete`와 부분 SQL 결과
- T11은 HTTP·Network·JSON 오류의 안전한 메시지와 입력 복구
- T12는 Direct RAG 회귀와 DB Snapshot 비교
- 동일 버전의 성공 결과는 재사용 가능, 코드 변경 후 영향받은 기능은 다시 검사

##### Testing Architecture · 화면 검증과 실제 업무 검증을 분리합니다

- Unit/Contract는 결정적 테스트, skip은 미검증
- Fixture UI는 21개 정상·실패 표시, 실제 DB 결과로 기록 금지
- Live API는 실제 Tool·출처·DB 대조, 비용 발생 승인 필요
- Live E2E는 Browser ↔ API ↔ 실제 업무
- 비용이 낮고 재현 가능한 검사를 먼저 수행

#### 회귀 검증

##### 기존 API·DB·실행 기록을 다시 검증합니다

- 정적 파일 `/`·`/static/styles.css`·`/static/app.js`
- 기존 API `/health`·`/api/v1/rag/ask`·`/api/v1/agent/ask`
- 기존 pytest는 `python -m pytest -q -ra`, skip은 미검증
- DB Snapshot은 실습 전후 집계·Hash 비교, 외부 수정 여부도 확인
- 정적 경로에서 `.env`·원본 로그 접근 불가 확인
- Snapshot 일치는 실습 구간의 관측이며 운영 전체의 변경 방지를 증명하지 않음

#### 팀 프로젝트 준비

##### 팀 프로젝트 준비 · 서비스 완성 기준

- 역할은 Data Analysis·AI Core·Agent Platform·Infra
- 역할별로 Gold Set, 모델·평가, Tool 계약·API·UI 연결, 환경·Secret·장애 대응 결정
- 127.0.0.1 단일 Worker 교육용 서비스이며 인터넷에 공개하지 않음
- 운영에는 인증·인가·HTTPS·접근 정책·요청 제한·관측성 별도 설계
- 다음 수업은 Agile·GitLab·역할 분담과 팀별 API 계약

#### 실습

##### 실습 08 안내 · 최종 서비스 검증 및 제출

- 준비물은 완성 프로젝트, 기존 테스트, Postman, Browser DevTools
- 01_basic은 대표 RAG·SQL·복합 업무 결과 확인, 기준은 5개 Tool의 실제 수행
- 02_intermediate는 7개 업무와 근거 부족·미완료·실패·Direct RAG 회귀 검사, 기준은 API 계약 유지
- 03_advanced는 DB Snapshot·Latency·안전성·독립 테스트와 코드 리뷰, 기준은 검증 범위와 미검증 항목 기록
- 남길 결과는 최종 Checklist, 실제 업무 결과, 회귀 검사, 변경 파일 목록
- 완료 기준은 대표 7개 업무와 기존 API 확인, 실패·미완료를 그대로 기록
- 코드 생성 완료는 서비스 완료가 아님

**핵심:** Fixture·HTTP 계약·Live E2E의 증거를 분리하고 미검증 항목까지 기록
