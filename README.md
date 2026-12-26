# JDSAM | Empirical study companion

**연구 설계 및 결과 공개용 초안 v0.1**  
이 패키지는 실제 실험 결과를 포함하지 않는다. RQ1–RQ3 결과는 이 패키지에 이관하지 않았고 RQ4는 전문가 2명 참여를 계획한 탐색적 평가다. 예시 수치는 프로그램 검사용이다.

## 연구 목적

AI가 개발, 검증, 리뷰를 수행할 때 기존 승인이 어떤 근거에 의존했는지 재구성한다. 승인 범위의 각 요소를 적용 조건과 속성의 쌍으로 표현한다. 자동 분석의 탐지, 진단, 보완 결과와 인간이 원본을 근거로 내린 판단을 각각 평가한다.

| 질문 | 비교 단위 | 확인할 결과 |
|---|---|---|
| RQ1a | 동일 최초 기록의 의무별 B1과 B2 | 미충족 탐지와 미확인 분포 |
| RQ1b | 독립 동작 시험으로 확인된 기존 오승인 | 초기 리뷰에서 놓친 실제 요구 위반 중 추가로 지목한 건수 |
| RQ2 | 프로젝트, 단계, 필드, 관계 | 반복되는 원인과 반례 |
| RQ3 | 동일 정책과 최초 요청 범위의 보완 전후 | 완전 회복, 부분 승인, 미해결 |
| RQ4 | 동일한 사실을 서술형과 구조화 형식으로 제시 | 두 전문가가 승인 범위와 그 근거를 재구성한 사례 |

## 읽는 순서

1. [연구 설계와 저장소 운영](docs/01-study.md)
2. [자동 실험 자료와 판정 규칙](docs/02-automated.md)
3. [전문가 평가 절차와 배정](docs/03-human.md)
4. [R-12 비교 예시](materials/R12.md) 및 [참여자용 지침](materials/task.md)
5. [데이터 명세와 채점](docs/04-data.md)
6. [결과 보고서](results/REPORT.md) 및 [논문 수치 추적표](results/trace.csv)
7. [공개 전 점검](docs/05-release.md)

## 저장소 구조

```text
jdsam-empirical-study/
├── README.md
├── docs/             연구 설계, 분석 규칙, 데이터 명세, 공개 절차
├── materials/        공통 과제, 비교 예시, 2인 배정표
├── templates/        실제 입력용 빈 CSV와 변경 기록
├── examples/         가상 입력 전용
├── scripts/          입력 검사, 요약, 테스트
├── results/          보고서 양식, 논문 추적표
└── .gitignore        로컬 원자료 및 생성물 제외
```

## 빠른 실행

Python 3.10 이상, 외부 패키지 없음. 저장소 최상위에서 실행한다.

```bash
python scripts/test_summary.py
python scripts/summary.py examples generated/demo
```

출력은 generated/demo/summary.csv 및 audit.csv다. 입력 예시는 채점 경계 조건 확인용이며 2인 본 연구 배정표와 무관하다. 실제 분석 시 templates의 reference.csv와 responses.csv를 private/run01에 복사하고 채운 후 다음 명령을 실행한다.

```bash
python scripts/summary.py private/run01 generated/run01
```

자동 집계는 RQ4의 고유한 최대 승인 범위 일치, 근거 연결, 오승인, 미확인 승인, 시간과 삽입 오류 대응에 한정한다. RQ1–RQ3은 기존 연구 코드 및 실제 실행 기록과 연결해야 한다. 이 저장소에서 모델 자체를 재실행할 수는 없다. 원자료 접근이 제한되면 공개 결과의 재현 범위를 명시한다.

## 공개 상태

현재 공개 저장소 주소, 논문 DOI, 저작권 허락, 데이터 공개 범위는 미확정이다. 연구자 이름, 회사명, 참여자 식별 정보는 공개본에 자동으로 넣지 않는다.
