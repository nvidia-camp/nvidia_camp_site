# Day49 강의 목차 · AI Infrastructure · Docker & Cloud

- 원자료: `20261224_Day05_AI_Infrastructure_GitBash_v5.html` · 2026.12.24 (목) · Day 49 · AI Agent 엔지니어링 및 서비스 개발
- 범위: 도입 5개, 8교시 85개 화면. 총 90개 화면
- 교시는 HTML의 chapters에 대응하며 교시 이름과 화면 제목은 원문 표기 (`DATA.scenes[].title`)

## 강의 목차

```text
AI Infrastructure · Docker & Cloud
├─ 도입
│  ├─ Agent를 실제 서비스하는 Infrastructure
│  ├─ 목차
│  ├─ 현업 AI 시스템에서 오늘 구축하는 인프라
│  ├─ 12월 24일 · Infrastructure 선행 교육
│  └─ 오늘의 교시별 실습과 두 가지 통합 실습
├─ 1교시 · Infrastructure · Docker
│  ├─ 배포 대상 · 11월 27일 기술보고서 Agent
│  ├─ Infrastructure는 프로그램이 동작하는 기반
│  ├─ CPU·GPU·RAM·VRAM·Storage
│  ├─ Client와 Server는 컴퓨터의 역할이다
│  ├─ Linux · Kernel · 배포판 · Shell
│  ├─ Linux 핵심 명령어 · 어디서 오류를 찾는가
│  ├─ venv · Virtual Machine · Container
│  ├─ Docker의 구성 요소
│  ├─ Image와 Container의 생명주기
│  ├─ 구축 전 사전 확인 · 실패를 먼저 줄인다
│  └─ 1교시 실습 · 첫 Image와 Container 실행
├─ 2교시 · 컨테이너 개발환경
│  ├─ 명령어를 입력하는 세 가지 장소
│  ├─ WSL 2와 Docker Desktop · Windows에서 Linux 실행하기
│  ├─ Python 3.13 Base Image 받기
│  ├─ 개발용 Container 만들기 · 첫 실행
│  ├─ Container 내부로 들어가 Python 확인
│  ├─ Python 라이브러리를 설치하는 이유
│  ├─ 컨테이너에서 check_dev.py 만들고 실행하기
│  ├─ VS Code에서 같은 컨테이너의 파일 열기
│  ├─ Bind Mount와 Named Volume · 파일은 어디에 남을까?
│  ├─ CUDA GPU 사용은 왜 설정이 더 필요한가
│  ├─ GPU 지원 점검 · 실패하면 멈추고 원인 확인
│  ├─ 직접 설치한 환경을 재현 가능한 Image로 전환
│  └─ 2교시 실습 · 컨테이너 개발환경 완성
├─ 3교시 · Agent · DB 배포
│  ├─ 원본 Agent와 DB 초기화 프로그램은 분리한다
│  ├─ Dockerfile · Image를 만드는 명세
│  ├─ Local GPU와 AWS CPU · 같은 코드, 다른 실행환경
│  ├─ Docker Compose · Agent와 DB를 연결한다
│  ├─ STEP 1 · 환경변수 만들고 GPU Image Build
│  ├─ STEP 2 · PostgreSQL + pgvector 초기화
│  ├─ STEP 3 · GPU 환경과 실제 모델 준비
│  ├─ STEP 4 · 실제 E5로 보고서 벡터 180개 생성
│  ├─ STEP 5 · DB의 실제 결과를 검증한다
│  ├─ STEP 6 · 외부 접속 경로와 TLS 준비
│  ├─ STEP 7 · Agent Container 실행 및 본인 접속
│  └─ 3교시 실습 · GPU Agent와 DB 서비스 구축
├─ 4교시 · 오전 통합 실습
│  ├─ 오전 통합 시연 · 같은 Wi-Fi에서 실제 Agent 호출
│  ├─ 오전 통합 시연 · DB를 백업해 오후에 전달
│  └─ 4교시 실습 · Local 통합 · 상호 접속과 DB 전달
├─ 5교시 · IT 보안 · Cloud
│  ├─ 오후 시작 · 서비스를 공개하기 전에 IT 보안
│  ├─ 인증(Authentication)과 인가(Authorization)
│  ├─ Firewall·Security Group · 통신 허용 범위
│  ├─ SSH와 HTTPS · 전송 중 데이터 보호
│  ├─ Secret 관리와 이미지 공급망 보안
│  ├─ Container 보안과 실제 Agent의 비용 통제
│  ├─ Cloud Computing · 자원을 네트워크로 이용
│  ├─ AWS · GCP · Azure · 같은 역할의 서비스
│  ├─ Region·AZ·VPC·Subnet · 서버가 놓이는 위치
│  ├─ EC2 · EBS · S3는 서로 다른 역할
│  ├─ S3 사용 시연 · 비공개 Bucket에 파일 저장
│  ├─ AWS는 누구나 무료인가? · 계정별 정확한 확인
│  ├─ EC2 사양과 비용 · 작은 서버가 항상 좋은 것은 아니다
│  ├─ AWS 자원을 생성하기 전 · 비용 및 보안 Gate
│  └─ 5교시 실습 · AWS 계정·보안 확인 및 S3 사용
├─ 6교시 · AWS EC2 구축
│  ├─ STEP 01 · 개인 AWS 계정에 로그인
│  ├─ STEP 02 · 서울 Region에서 EC2 생성 화면
│  ├─ STEP 03 · AMI와 아키텍처 선택
│  ├─ STEP 04 · Instance Type 선택
│  ├─ STEP 05 · SSH Key Pair 생성 및 안전한 보관
│  ├─ STEP 06 · VPC와 Public Subnet 설정
│  ├─ STEP 07 · Security Group Inbound 규칙
│  ├─ STEP 08 · EBS 저장소와 Tag 설정 후 Launch
│  ├─ STEP 09 · EC2 상태 및 공인 IP 확인
│  ├─ STEP 10 · Windows에서 SSH로 EC2 접속
│  ├─ STEP 11 · 오전 프로젝트 전달 및 Ubuntu 자원 확인
│  ├─ STEP 12 · Ubuntu에 Docker Engine과 Compose 설치
│  └─ 6교시 실습 · 개인 EC2 및 Docker 구축
├─ 7교시 · AWS Agent 배포
│  ├─ STEP 13 · AWS CPU 실행환경 구축
│  ├─ STEP 14 · 새 DB에 오전 백업 복원
│  ├─ STEP 15 · 복원한 DB와 권한을 다시 검증
│  ├─ STEP 16 · 같은 Model Revision으로 CPU 추론
│  ├─ STEP 17 · AWS TLS 준비와 Agent 서비스 실행
│  ├─ STEP 18 · 다른 수강생의 EC2 Agent 호출
│  ├─ CPU 서비스 운영 · 실제 자원과 응답시간 확인
│  └─ 7교시 실습 · AWS CPU Agent 및 DB 복원
└─ 8교시 · 배포 자동화와 운영
   ├─ 장애 대응 · 오류를 단계별로 좁힌다
   ├─ 운영 시연 · 재시작과 데이터 영속성 검증
   ├─ 배포 자동화 · 명령 하나로 Agent와 DB 준비하기
   ├─ 기존 DB가 있다면 어떤 단계를 건너뛸까?
   ├─ 실습 1 · 실행 계획을 먼저 읽기
   ├─ 실습 2 · 한 줄로 실행하고 서비스 확인하기
   ├─ AWS 비용 정리 · Stop과 Terminate 구분
   ├─ 실무 산출물 · 필요한 문서 두 종류
   ├─ 오늘의 완료 기준 · Local과 Cloud에 같은 Agent를 서비스
   └─ 8교시 실습 · Cloud 통합 · 서비스 검증과 운영
```
