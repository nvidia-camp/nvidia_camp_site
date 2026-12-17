# Day47 강의 목차 · Unstructured Data Processing

- 원자료: `20261222_Day03_Unstructured_Data_Processing_강의자료_v3.html` · 2026.12.22 (화) · Day 47 · AI Agent 엔지니어링 및 서비스 개발
- 범위: 도입 5개, 8교시 72개 화면. 총 77개 화면
- 교시는 HTML의 chapters에 대응하며 교시 이름과 화면 제목은 원문 표기 (`DATA.scenes[].title`)

## 강의 목차

```text
Unstructured Data Processing
├─ 도입
│  ├─ 비정형 데이터를 검색과 학습에 전달한다
│  ├─ 목차
│  ├─ 현업 AI 시스템에서 오늘 처리하는 데이터의 위치
│  ├─ 교육과정 · 전체 일정
│  └─ Data Engineering · 4일간의 실습 일정
├─ 1교시 · 비정형 구조 분석
│  ├─ 비정형 데이터는 왜 별도의 처리가 필요한가?
│  ├─ 전처리 업무에서 언제 어떤 문서를 작성할까?
│  ├─ 직접 수집한 데이터와 제공해드리는 데이터
│  ├─ 원본 파일과 해석된 결과는 어떻게 다른가?
│  ├─ 파일 구조를 조사하는 실행 코드
│  ├─ 원천 데이터 구조 분석서를 작성한다
│  ├─ 품질관리 계획서 · 비정형 데이터의 기준
│  └─ 실습 01 · 원천 구조 조사 및 품질 기준 수립
├─ 2교시 · PDF Parsing
│  ├─ PDF Parsing · 페이지와 저장 객체를 해석한다
│  ├─ 텍스트 기반 PDF와 이미지 기반 PDF
│  ├─ PDF 페이지와 추출 텍스트를 나란히 확인한다
│  ├─ 페이지별 텍스트를 추출하고 저장한다
│  ├─ Bounding Box · PDF 객체의 좌표를 추출한다
│  ├─ Reading Order · 텍스트의 순서를 복원한다
│  ├─ 표는 텍스트 줄이 아니라 행·열 관계로 복원한다
│  ├─ 좌표 규칙으로 표를 추출한다
│  ├─ 반복 머리말·꼬리말과 파싱 누락을 검토한다
│  └─ 실습 02 · PDF Parsing과 읽기 순서 검토
├─ 3교시 · Excel · HTML Parsing
│  ├─ Excel 문서 Parsing · Table과 보고서의 차이
│  ├─ Workbook · Worksheet · Cell · Merged Cell
│  ├─ 실제 Sheet의 구조와 병합 영역을 추출한다
│  ├─ 표의 Header와 수식은 의미에 맞게 다룬다
│  ├─ HTML Parsing · 수집한 문서에서 의미 있는 영역을 찾는다
│  ├─ DOM Tree와 CSS Selector
│  ├─ 불필요한 영역을 제외하고 본문을 저장한다
│  ├─ Excel·HTML 전처리 규칙을 설계서에 갱신한다
│  └─ 실습 03 · Excel과 HTML 구조 복원
├─ 4교시 · OCR
│  ├─ OCR · 이미지에 포함된 문자를 텍스트로 변환한다
│  ├─ OCR 실행 환경과 적용 판단
│  ├─ Grayscale · 잡음 제거 · Thresholding
│  ├─ Otsu 이진화 · 밝기 분포를 이용한 경계
│  ├─ 실제 OCR 결과를 원문과 비교한다
│  ├─ OCR을 실제 코드로 수행한다
│  ├─ CER · WER · 사람의 검토
│  ├─ OCR 처리 기준과 실패 상태를 기록한다
│  └─ 실습 04 · OCR과 전처리 비교
├─ 5교시 · 이미지 전처리
│  ├─ 이미지 전처리 · 실제 모델 입력을 준비한다
│  ├─ Pixel Array · 이미지와 실제 수치의 관계
│  ├─ BGR과 RGB · 색공간 변환
│  ├─ Pixel의 밝기 분포를 확인한다
│  ├─ Resize · Padding · Center Crop 비교
│  ├─ 이미지 전처리 결과를 원천과 분리해 저장한다
│  ├─ Pixel Scaling · HWC와 CHW
│  ├─ 전처리와 Data Augmentation을 구분한다
│  └─ 실습 05 · 실제 이미지 전처리
├─ 6교시 · 데이터셋 · Labeling
│  ├─ Label과 Annotation · 모델이 학습할 정답을 정의한다
│  ├─ 데이터 라벨링 기준서 · 판단을 일관되게 한다
│  ├─ 데이터 라벨 검수표와 프로그램용 labels.csv
│  ├─ 합성 신호의 표본과 시간 구간
│  ├─ 신호 원본을 Python으로 읽고 Window를 확인한다
│  ├─ DICOM · 합성 팬텀의 픽셀과 태그
│  ├─ DICOM과 영상 파일의 처리 방식
│  └─ 실습 06 · 데이터셋과 라벨 검수
├─ 7교시 · Metadata · Chunking
│  ├─ Metadata · 데이터 자체를 설명하는 데이터
│  ├─ 문서 레코드와 Chunk 레코드는 어떤 관계인가?
│  ├─ Chunking · 검색에 적합한 단위로 분할한다
│  ├─ Chunk Size와 Overlap이 달라지면 결과도 달라진다
│  ├─ 실제 Chunk의 원천 위치를 확인한다
│  ├─ Chunk 생성 코드를 구현하고 원문을 검증한다
│  ├─ Chunk·Metadata 명세서를 작성한다
│  ├─ 데이터 품질검증 · 자동 검사와 사람 검토
│  ├─ 품질검증 결과보고서 · 실제 근거로 판정한다
│  └─ 실습 07 · Metadata·Chunking 및 품질검증
└─ 8교시 · 통합 Pipeline
   ├─ 비정형 데이터 전처리 Pipeline · 형식별 경로를 통합한다
   ├─ 프로젝트 구조와 모듈별 책임
   ├─ 통합 실행 · 실제 입력에서 산출물까지
   ├─ 실행 결과와 실패 기록을 확인한다
   ├─ 실행 산출물과 실제 값 확인
   ├─ 실행 전후 검증 · 원천 보존과 결과 재현
   ├─ 데이터 전처리 결과보고서 · 실제 수행 결과를 설명한다
   ├─ 데이터셋 명세서 · 다음 담당자가 사용할 정보를 전달한다
   └─ 실습 08 · 통합 Pipeline 및 실무 결과보고
```
