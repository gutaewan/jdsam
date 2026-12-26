# 04 데이터 명세 및 분석

모든 CSV는 UTF-8, 쉼표 구분이다. 내부 키는 의미가 변하지 않도록 유지한다. 값 안의 쉼표와 줄바꿈은 표준 CSV 인용 규칙을 따른다. 실명은 사용하지 않는다.

## 자동 실험 입력 양식

- cycles는 한 사이클에 한 행이다. project와 commit, requirement와 version, policy, 최초 기록 경로를 연결한다. behavior는 PASS, FAIL, UNKNOWN 중 하나이며 독립 실행 자료를 별도로 연결한다. matched_violation은 동일 범위에서 확인된 추가 탐지 여부다.
- obligations는 (cycle_id, scope_id, obligation_id)마다 한 행이다. stage와 field는 문제의 판단 위치다. b1과 b2는 독립 및 도구 상태, evidence_ref는 원본 위치다. 구조 및 오류 코드는 여러 값이면 |로 연결한다.
- paths는 경로 단위, recovery는 최초 보완 대상 단위다. before와 after를 바꾸지 않고 버전별로 추적한다. 타임스탬프는 시간대가 있는 ISO 8601을 쓴다.
- facts는 C1과 C2의 사실 대응표다. 의미상 누락 또는 추가된 정보가 있으면 재작성한 후 배정한다.

## RQ4 자동 집계용 두 파일

| 열 | 입력 규칙 |
|---|---|
| reference.case_id | 유일한 사례 ID. 실제 배정표와 대조 |
| supported, unmet, unknown | 요청 범위 안의 서로 겹치지 않는 S, N, U. 하나라도 미충족이 확인된 요소는 N으로 처리 |
| maximum | 정책상 유일한 최대 범위. S의 부분집합 |
| record_status | as_is 일반 원기록, injected 의도적 오류, clean 별도 정확성 점검용 정상 기록 |
| reviewer, condition | A 또는 B, C1 또는 C2 |
| estimated_max | 참여자가 식별한 최대 범위 |
| approved | 실제 승인한 범위. 최대 범위와 달라도 기록 그대로 보존 |
| evidence_ok | 필요한 원본 위치 및 의미가 모두 정확하고 핵심 반대 근거를 놓치지 않았으면 1, 아니면 0. 분석자가 explanations에 이유를 남긴다 |
| review_sec | 최초 판단 제출까지 유한한 양수 초 |
| flag_error | 일반 기록 NA. 점검에서 오류를 명시하면 1, 아니면 0. 삽입된 바로 그 오류인지는 explanations에서 별도 확인 |

집합은 e1|e2처럼 작성한다. 빈 집합은 NONE이고 누락값과 구별한다. 전체 요청 범위와의 일치, 전문가와 사례의 배정, 미응답은 분석 전에 사람이 원자료와 대조한다. 결측은 임의로 NONE이나 0으로 바꾸지 않는다. 불완전한 행은 별도 보존하고 deviations에 원인과 지표별 제외 수를 적는다. 이 스크립트는 완전한 행만 받는다.

## 출력 해석

audit.csv는 제출별 판정, summary.csv는 개인 × 형식 × 기록 종류별 집계다. 각 항목의 _n은 분자, _den은 분모다. 분모 0이면 분자는 NA다.

- exact는 estimated_max와 maximum이 정확히 일치한 수다. grounded는 이 중 근거 설명까지 충족한 수이며 분모는 전체 유효 제출이다.
- false_approval은 N이 있는 사례 중 approved가 N과 교차한 수다. unverified는 U에 대한 같은 계산이다. 하나의 사례에서 둘 다 발생할 수 있다. 이를 실제 소프트웨어 결함 수로 해석하지 않는다.
- flagged는 점검 기록에 오류가 보고된 수다. 정상 기록에서는 잘못된 경고다. 삽입 오류를 정확히 짚고 원본으로 수정한 비율은 서술 근거를 따로 채점한다.
- median_sec는 시간 중앙값이다. Raw TLX는 workload.csv의 6개 부담 방향 점수를 블록별 평균한 뒤 동일 형식 블록 평균으로 요약한다. 자동 계산 대상에서 제외했다.
- 사례별 비교는 두 사람의 일반 사례를 case_id로 연결해 둘 다 맞음, C1만, C2만, 둘 다 틀림의 네 칸을 작성한다. 누락 쌍은 분리한다. 개별 형식 간 차이와 사례별 차이가 같은 방향인지 확인한다.

## 검산

R-12에서 maximum=return, approved=return|state, unmet=state라면 최대 범위를 맞혀도 실제 오승인이 가능하다. unknown=state이고 unmet=NONE이면 미확인 승인만 기록한다. 둘 다 올바르게 구분하는지 예시와 테스트에서 확인한다.
