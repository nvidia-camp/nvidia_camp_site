# Day53 강의 목차 · LangGraph

- 원자료: `20261231_Day09_LangGraph_강의자료_v7.html` · 2026.12.31 (목) · Day 53 · AI Agent 엔지니어링 및 서비스 개발
- 범위: 도입 4개, 5교시 55개 화면, 정리 2개. 총 61개 화면
- 교시는 HTML의 chapters에 대응하며 교시 이름과 화면 제목은 원문 표기 (`DATA.scenes[].title`)

## 강의 목차

```text
LangGraph
├─ 도입
│  ├─ Agent Engineering ①
│  ├─ 오늘의 학습 순서
│  ├─ 전체 지도 · Agent 안의 LangGraph
│  └─ 지금까지의 학습과 다음 단계
├─ 1교시 · 첫 Graph · State · Node
│  ├─ 1교시 · 첫 Graph와 State, Node
│  ├─ 왜 LangGraph가 필요한가?
│  ├─ LangChain과 LangGraph는 무엇이 다를까?
│  ├─ 현업 사례 · 고객센터의 반품 처리
│  ├─ Graph를 이루는 기본 요소
│  ├─ 개발 환경 준비
│  ├─ 최소 Graph 실행 · echo
│  ├─ State는 업무의 진행 상황이다
│  ├─ TypedDict로 State의 키와 자료형 선언하기
│  ├─ Node는 하나의 작업을 담당하는 함수
│  ├─ 부분 갱신이 적용되는 순간
│  └─ 실습 1 · 첫 Graph 실행과 State 갱신
├─ 2교시 · Edge · Reducer
│  ├─ 2교시 · Edge로 순서를 정하고 실행 기록 남기기
│  ├─ StateGraph는 Graph 설계 객체다
│  ├─ Node의 이름과 함수 객체를 매핑한다
│  ├─ START와 END는 가상의 시작·종료 지점
│  ├─ compile()과 invoke()의 차이
│  ├─ Node와 Edge를 하나씩 등록해 보자
│  ├─ 순차 Graph 직접 구현
│  ├─ 오류가 발생하는 지점을 찾아보자
│  ├─ Reducer는 이전 값과 새 값을 어떻게 합칠까요?
│  ├─ 갱신과 누적을 직접 비교
│  └─ 실습 2 · 순차 Graph 연결과 기록 확인
├─ 3교시 · 조건 분기 · Routing
│  ├─ 3교시 · 조건 분기와 Routing
│  ├─ 고정 Edge와 Conditional Edge
│  ├─ Router는 무엇을 기준으로 선택할까?
│  ├─ 분류 Node와 Routing Function을 분리
│  ├─ 경로 매핑으로 허용된 목적지를 명시
│  ├─ 사용자 요청으로 경로를 직접 바꿔 보기
│  ├─ Routing 구현 · 전체 Graph
│  ├─ 조건 분기 테스트에서 무엇을 봐야 하나?
│  ├─ 심화 · 분류기가 제안한 경로를 검증하기
│  └─ 실습 3 · 요청마다 한 경로만 실행하기
├─ 4교시 · Loop · 종료 조건
│  ├─ 4교시 · Loop와 종료 조건
│  ├─ 왜 Agent에서 Loop가 필요한가?
│  ├─ 종료 조건 없이는 계속 돌 수 있다
│  ├─ 시도 횟수는 언제 증가시키는가?
│  ├─ 재실행 가능한 오류를 분류한다
│  ├─ 시나리오별 반복 흐름 시뮬레이션
│  ├─ 다음 경로를 정하는 재시도 조건
│  ├─ Loop 구현 · 전체 예제
│  ├─ 업무 제한과 recursion_limit은 다른 안전장치
│  └─ 실습 4 · 재시도와 종료 조건 구현
├─ 5교시 · Tool · 통합 Graph
│  ├─ 5교시 · Tool과 Agent를 연결하고 실행 경로 검증하기
│  ├─ Node가 Tool에 넘길 값은 무엇일까요?
│  ├─ @tool로 기능을 명확하게 정의한다
│  ├─ 12월 30일에 만든 전력 예측 모델의 입출력
│  ├─ 전력 Tool을 직접 호출한 값과 Node의 결과 비교
│  ├─ 보고서 Agent에는 질문을 한 번만 전달합니다
│  ├─ 통합 Graph는 어떤 입력을 받고 무엇을 남길까요?
│  ├─ Node별 책임 및 State 변경
│  ├─ 통합 Graph의 실행 경로 따라가기
│  ├─ 통합 Graph에 분기와 종료 경로 연결하기
│  ├─ 실패 시나리오를 직접 예측하기
│  └─ 실습 5 · Tool 연결과 통합 Graph 검증
└─ 정리
   ├─ 오늘의 핵심 정리
   └─ 참고 자료와 검증 경계
```
