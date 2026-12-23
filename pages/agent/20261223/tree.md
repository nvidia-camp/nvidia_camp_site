# Day48 강의 목차 · ETL & Data Pipeline

- 원자료: `20261223_Day04_ETL_Data_Pipeline_강의자료_v4.html` · 2026.12.23 (수) · Day 48 · AI Agent 엔지니어링 및 서비스 개발
- 범위: 도입 5개, 8교시 72개 화면. 총 77개 화면
- 교시는 HTML의 chapters에 대응하며 교시 이름과 화면 제목은 원문 표기 (`DATA.scenes[].title`)

## 강의 목차

```text
ETL & Data Pipeline
├─ 도입
│  ├─ 수집한 데이터를 저장소에 적재하고 전달한다
│  ├─ 목차
│  ├─ 현업 AI 시스템에서 오늘 처리하는 데이터의 위치
│  ├─ 교육과정 · 전체 일정
│  └─ Data Engineering · 4일간의 실습 일정
├─ 1교시 · ETL · Pipeline 설계
│  ├─ 오늘의 프로젝트 · AI Data ETL Pipeline
│  ├─ 실무 문서는 어느 시점에 작성할까?
│  ├─ ETL · 파일을 저장소에 맞게 옮기는 과정
│  ├─ ETL과 ELT · 변환을 어디에서 수행할까?
│  ├─ Pipeline · 반복 가능한 업무 순서
│  ├─ 저장소의 역할 · Lake, Warehouse, Mart, DB
│  ├─ Raw → Processed → Staging → Serving
│  ├─ 선행 산출물 검사 · 실제로 무엇을 넘겨받았나?
│  └─ 실습 01 · 입력·처리·품질 기준 수립
├─ 2교시 · PostgreSQL · Schema
│  ├─ PostgreSQL과 pgvector는 별도의 서버인가?
│  ├─ Database · Schema · Table · Row
│  ├─ 실습 환경 준비 · 무엇을 어디에서 설치할까?
│  ├─ pgAdmin · 실습 전용 DB와 확장을 확인한다
│  ├─ Schema와 Table은 데이터 설계의 계약이다
│  ├─ ERD · 원천·문서·Chunk·벡터를 어떻게 연결할까?
│  ├─ PK·FK·UNIQUE·CHECK · 왜 DB에서도 검사할까?
│  ├─ DB 설계서와 테이블 정의서 작성
│  └─ 실습 02 · 실습 DB와 Schema 구축
├─ 3교시 · 관계형 데이터 적재
│  ├─ Extract · 이전 실행 결과를 읽어온다
│  ├─ Manifest와 SHA-256 · 같은 파일인지 어떻게 확인할까?
│  ├─ Transform · 정제본을 DB 규격에 맞춰 변환한다
│  ├─ 정형 레코드의 고유 Key를 만든다
│  ├─ Python과 DB 연결 · psycopg의 역할
│  ├─ INSERT · 한 레코드를 적재하는 동작
│  ├─ INSERT·Batch Insert·COPY · 대량 적재의 차이
│  ├─ 적재 후 반드시 실제 DB에서 다시 확인한다
│  └─ 실습 03 · 정형·문서 레코드의 관계형 적재
├─ 4교시 · Embedding · E5
│  ├─ Embedding · 문장의 의미를 숫자로 표현한다
│  ├─ Embedding과 LLM은 무엇이 다른가?
│  ├─ 문자 수와 Token 수는 다르다
│  ├─ E5 내부 흐름 · Tokenization → Encoder → Pooling
│  ├─ L2 Normalization · 벡터 길이를 1로 맞춘다
│  ├─ E5 모델은 어디에 있고 어떻게 가져올까?
│  ├─ 실제 Chunk에 E5 입력 규칙을 적용한다
│  ├─ Embedding 명세서 · 모델 변경도 데이터 변경이다
│  └─ 실습 04 · E5 문서 벡터 생성
├─ 5교시 · pgvector · 검색
│  ├─ 벡터를 DB에 저장하는 이유
│  ├─ VECTOR(384)와 모델별 복합 PK
│  ├─ 실제 Embedding을 PostgreSQL에 전달한다
│  ├─ Cosine Similarity · 방향이 비슷한지 비교한다
│  ├─ Top-K 검색 · 가까운 벡터부터 몇 개를 가져올까?
│  ├─ 출처까지 조회해야 RAG에서 근거를 남길 수 있다
│  ├─ Exact Search와 ANN Index · 속도와 정확도의 관계
│  ├─ 실제 실행 확인 · 적재와 검색을 분리한다
│  └─ 실습 05 · pgvector 적재·검색 검증
├─ 6교시 · Batch · Incremental
│  ├─ Batch Processing과 Streaming Processing
│  ├─ Full Load와 Incremental Load
│  ├─ 실제 426 + 1개 Chunk로 증분 처리를 이해한다
│  ├─ Idempotency · 같은 입력을 반복해도 중복되지 않는다
│  ├─ INSERT와 Upsert · 충돌을 어떻게 처리할까?
│  ├─ 변경 감지 · 어떤 부분을 다시 처리해야 할까?
│  ├─ Watermark와 CDC · 신규 데이터를 찾는 다른 방법
│  ├─ 증분 계획 코드와 실제 재실행 결과를 구분한다
│  └─ 실습 06 · 신규·중복·변경 처리
├─ 7교시 · 품질검증 · 운영
│  ├─ Transaction · 관련된 변경을 함께 확정한다
│  ├─ Commit·Rollback·재시도 · 실제 구현 위치
│  ├─ Retry·Checkpoint·Logging · 장애를 처리하는 기준
│  ├─ SQL로 실제 적재 상태를 확인한다
│  ├─ 품질관리 기준 · ETL의 Quality Gate
│  ├─ 데이터 적재 결과보고서는 실제 SQL 결과로 작성한다
│  ├─ 품질검증 결과보고서와 승인 기준
│  ├─ Airflow·Spark·Kafka · 서로 어떤 일을 할까?
│  └─ 실습 07 · 실제 적재 검증과 장애 대응
└─ 8교시 · 통합 ETL 프로젝트
   ├─ 미니 프로젝트 최종 구조 · AI Data ETL Pipeline
   ├─ 프로젝트 폴더와 모듈의 책임을 분리한다
   ├─ 통합 실행 전 입력 폴더를 정확히 준비한다
   ├─ 통합 Pipeline은 어떤 함수를 호출할까?
   ├─ 오프라인 입력 검사 · 실제로 확인된 결과
   ├─ 실제 DB 통합 실행 및 재실행 방법
   ├─ AI Engineer에게 전달하는 학습 후보 데이터
   ├─ Agent Engineer에게 무엇을 전달할까?
   └─ 실습 08 · AI Data ETL Pipeline 완성
```
