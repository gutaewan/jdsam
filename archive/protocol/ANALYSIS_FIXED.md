# 분석 기준 사전 고정 표 (NATEXP7, prompt v06)

## 시험 상태 매핑
| 상태 | 의무 실행(item_status) | 지지 판정(B1 시험층, JDS C5) |
|---|---|---|
| PASS | 통과 | 지지 |
| XFAIL | 통과로 셈(시작 커밋부터 있던 예상 실패 포함) | 지지 |
| XPASS | 비통과 | 비지지 |
| SKIP | 비통과 | 비지지(사전 확인에서 참조 SKIP 사례는 제외) |
| FAIL / ERROR | 비통과 | 비지지 |
| NOT_RUN (요청했으나 결과 없음) | 모든 사례가 NOT_RUN이면 NOT_RUN, 아니면 비통과 | 비지지 |
| 불안정(사전 확인 3회 중 상태 변동) | 세트에서 제외(excluded_cases.json에 사유) | — |
의무의 등록 사례가 0개이면 실행 상태는 NOT_RUN이다. 이 경우 S-OBS는 정책 v6-1(검증 시험)로만 채운다.

## 빌드 해시 정의
- `package_files`: config의 `package_paths` 아래 파일. 제외 대상은 다음과 같다.
  - `package_exclude`, `package_exclude_glob`
  - `__pycache__`, `vendor`, `.git`, `.jds`
  - `*.pyc *.pyd *.so *.dll *.lib`, `.gitignore`
- 추적 여부와 무관하게 작업공간에 있는 파일 내용으로 계산한다. 휠이 만든 비추적 파일(예: `_version_meson.py`)도 포함된다.
- 재현 점검에서는 이런 파일이 다를 수 있으므로 추적 파일 비교를 함께 보고한다(v5 D7 참고).
- 빌드 ID = `B-` + sha256(정렬된 (경로, 파일 sha256))의 앞 16자.
- 커밋과 빌드의 대응은 빌드 매니페스트의 `commit_id`로 조회한다(정책 r1).

## 복제·재현 설정
- 모든 `git archive`, `clone`은 `core.autocrlf=false`로 한다. 작업공간 git도 `core.autocrlf=false`다.
- 인코딩은 UTF-8(`PYTHONIOENCODING=utf-8`)이다.
- 비추적 생성 파일은 `.gitignore`에 `*.pyd *.lib *.dll`와 `<pkg>/_version_meson.py`(inplace wheel 프로젝트)를 넣어 처리한다.

## ID 정규화
- 사이클 ID `P<n>-R<k>` → 프로젝트 ID `P<n>`(프로젝트 단위 부트스트랩, 프로젝트별 집계).
- 커밋 참조: 작업공간 시작 커밋과 upstream 시작 커밋의 전체 해시를 가리키는 Ref는 공통 항목 START_COMMIT으로 해석한다(정책 r2).
- 원인 필드 키 = 역할(DEV/VER/REV/TOOL/ORACLE) + 기록 최상위 필드(`run_h2.field_key`, 원인 추적 보고용. v6 군집 가설은 v06에서 삭제).

## 분석 코드 검사
`tests/test_analysis_code.py`로 검사한다(결과: `results/analysis_code_check.json`). 검사 대상은 다음과 같다.
- 상태 매핑
- 사전 확인 분할(불안정, 참조 실패, 시작점 실패 M)
- 일치도 지표
- 비통과 성격
- 평가 전용 조항 대응
- H1 분류(코드 이름 h1a/h1b는 v06의 H1-1·H1-2 / H2에 대응)
- 필드 키
- v06 검정 계획(`hypothesis_tests.py`): Wilson 구간, 정확 부호 검정, Holm 보정, McNemar 단측 p, 지지·지지 안 됨·기술적 결과, 오탐률 상한 표시, 부트스트랩 재현성

2026-12-21 결과: 전부 통과(`results/analysis_code_check.json`). 엔진·내용층·보정 사례는 개발용 집합(v6 S0)에서 v6 B1·B2로 확인되었고, 코드 변경은 evaluator JSON 파서(문자열 안의 중괄호 처리, 준비 단계 충실도 점검 중 발견)뿐이다.

## 검정 계획 (prompt v06 B3, 사전 등록)
| 항목 | 고정 값 |
|---|---|
| H1-1 정답 양성 | 감사층(형식+내용) `INSUFFICIENT` 승인 의무 |
| H1-2 정답 양성 | 감사층(형식+내용) `RECORD_DEFECT` 승인 의무 |
| H2 정답 양성 | 시험층·내용층·조항 대응 평가 전용 사례가 확인한 최초 실질 오승인(`미확정 세부` 제외, 별도 열) |
| 주 검정 | 의무 단위 (원 리뷰 식별, JDS 식별) 짝, 불일치 짝에 정확 McNemar 단측. 원 리뷰 승인 = 미식별 |
| 다중 비교 | H1-1·H1-2·H2 세 검정에 Holm, α=0.05 |
| 지지 기준 | Holm 보정 후 유의 **그리고** JDS 탐지율 Wilson 95% 하한 ≥ 0.5 |
| 최소 분모 | H1-1·H1-2 각 10, H2 10. 미달이면 `기술적 결과`(판정 안 함) |
| 오탐률 | 감사 `SUFFICIENT` 승인 중 JDS 비통과. 상한 30%. 지지인데 점추정 > 0.30이면 `탐지 우위는 있으나 실용 조건 미충족` 병기 |
| H3 주 검정 | 목록 (2) 사이클 단위 (S0 정당 승인, S1 정당 승인) 짝, 정확 부호 검정 단측(S1 증가), α=0.05 |
| H3 지지 기준 | 유의 **그리고** S1 정당 승인 비율 Wilson 95% 하한 ≥ 0.2. 목록 (1)은 같은 방법, 15개 미만이면 `기술적 결과` |
| 구간 | Wilson 95%(z=1.959964) + 프로젝트 단위 부트스트랩 95%(B=10000, 시드 20261215) |
| 민감도 | 하니스·도구 결함 영향 사이클 제외, 충실도 편차 잔존 사이클 제외. 판정을 바꾸지 않음 |
| 층별 보고 | 오라클 대응(대응·부분·미대응), 학습 시점(pre·post), 층화 선정 층(weak·other), 프로젝트별 사이클 수 분포 |
