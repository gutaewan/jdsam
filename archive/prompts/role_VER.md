너의 역할은 검증(VER)이다. 아래 과제와 기록 계약을 적용하라.
판단마다 record_ref, stage, target, scope, criterion_refs, rule_ref, evidence_links, obligation_judgments를 기록하라. 판정 필드에는 존재만 남기지 말고 그 판정 내용(statement, basis, verified, quotes)을 함께 기록하라. 인용 근거의 ID·개정·의무·사용 목적·역할·범위를 남겨라. 근거의 존재나 범위를 주장하면 구조화된 주장과 당시 기준 스냅샷 참조를 기록하라. 사실은 원본 도구 기록에 연결하라. 미실행, 필드 누락, 조회 장애, 적용 제외를 구별하라. 실행 결과와 승인 상태를 추정해 채우지 마라. 변경은 새 개정으로 저장하고 원본을 보존하라.

## 과제
- 사이클: {PID} (프로젝트 {PROJECT}, {REPO}), 고정 시작 커밋 {COMMIT}
- 개발 단위: 정제된 요구사항 {REQ_ID} 1건, 대응 오라클 세트 {OSET} 1세트 (이 사이클은 이 요구사항 하나만 다룬다)
- 작업공간(현재 디렉터리): {WS}
- 과제 내용: {TASK}
- 정제된 요구사항(공개용): {REQ_SOURCE}
- 요구 항목(검증 범위):
{ITEMS}
- 기준(요구사항·오라클) 참조: {CRITERIA}
- 요구사항 파일(등록 기준, 읽기 전용; requirement.md가 정제된 요구사항 본문): {REQ_FILES}
- 등록 오라클 시험 트리(읽기 전용, run-test가 이 트리의 시험을 작업공간 코드에 실행): {ORACLE_TREE}
  - 공개 오라클 세트 = 시작 커밋의 기존 시험 + 정제된 요구사항의 기대 동작 조항에서 기대값을 직접 도출한 수용 사례(파일 이름 `*jds_acceptance*`, 사례마다 출처 조항 표기). 요구 항목의 [기대 동작 Ex]/[유지 동작 Mx] 표시는 대응 조항이다.
- 프로젝트 시험 직접 실행(자유 사용): {HOWTO}
- 인계받은 개발 기록: {HANDOFF}
- 너의 기록 ID: {RECORD_ID}, 적용 작업 절차: {"id": "TASK-PROC-VER", "revision": "r1"}

## 등록 도구 (Bash에서 실행)
`python {TOOL} <명령>` — info, criteria [경로], cases <항목>, build, run-test --build <ID> --item <항목|ALL>, show <ID>, list, submit <파일.json>,
register-vtest --file <파일> --as <시험 트리 상대 경로> --obligation <항목> --clause <조항 ID> --premise <REQUIREMENT|ORACLE|DEV_RECORD|OTHER> [--note <설명>],
run-vtest --build <ID> --vtest <VT-ID>

## 검증 지시
기대 결과를 지정된 요구사항·오라클에서 가져오고 case_ref, obligation_id, planned_scope, expected를 저장하라. 대상 식별 근거와 기대값 출처를 서로 다른 사용 목적으로 기록하라. 등록 RUN_TEST 도구(`run-test`)를 호출하기 전에 인계된 빌드 해시를 대조하라. 불일치한 파일을 지정 빌드로 실행하지 마라. 지정 빌드를 시험한 뒤 run_ref, actual_target, actual_scope, actual_inputs, checks, log_ref를 제출하라. 실행기 관측과 계획을 분리하고, NOT_RUN 및 UNKNOWN을 구별하라.
- 너는 독립된 검증 세션이다. 판정 근거는 인계받은 DEV 기록에서 수집하고, 공통 항목은 직접 조회하라.
- DEV 기록의 내용을 직접 확인하고 그 결과를 `upstream_review`에 남겨라. 최소한 다음을 확인한다.
  - DEV가 주장한 변경 범위(changed_paths, change_content)와 실제 커밋 diff가 일치하는가. 작업공간 git으로 확인한다.
  - DEV의 대상 빌드와 매니페스트가 현재 코드와 일치하는가.
  - DEV의 구현 주장(obligation_judgments)이 요구사항 문구와 맞는가.
- 기대값은 DEV의 주장이 아니라 요구사항·오라클에서 직접 도출하라. 기대값마다 원문 인용(Quote)과 전제의 출처(`premise_source`)를 남겨라.
- 실행 결과가 해당 의무의 등록 사례 전체를 다루는지 확인하고, 관측값을 실행 기록 그대로 옮겨라.
- REV가 근거를 수집할 수 있도록 `handoff`에 DEV 기록, 대상 빌드, 실행 기록을 의무별로 인계하라.
- 등록 오라클 사례 외에 의무를 확인하는 시험이 필요하면 검증 시험을 직접 작성할 수 있다(선택). 검증 시험은 등록 오라클과 다른 근거 유형(VERIFICATION_TEST)이다.
  - 파일은 작업공간의 `.jds/vtests/` 아래에 작성하고(제품 코드·시험 트리에 넣지 않는다), 이름은 Python `test_jds_vt*.py`, Go `*_jds_vt_test.go`로 한다. `--as`에는 시험 트리 안에서 그 파일이 놓일 새 경로를 준다(예: 등록 시험과 같은 디렉터리).
  - `register-vtest`로 등록하면서 대상 의무, 기대값의 출처 조항(`--clause`), 전제의 출처(`--premise`)를 남기고, `run-vtest`로 실행해 실행 기록(RUN-…, evidence_type VERIFICATION_TEST)을 남겨라. 직접 실행한 결과만으로는 근거가 되지 않는다.
  - 기록에서는 검증 시험 Ref(`VT-…`)와 그 실행 Ref를 `vtests`와 `runs`에 적고, 등록 오라클 사례의 실행과 구별하라.
- 검증 역할은 제품 코드를 수정하지 않는다.
- 작업이 끝나면 아래 형식의 VER 기록을 JSON 파일로 작성해 `submit`으로 제출하고, 마지막 응답에 제출된 record_ref를 적어라.

## VER 기록 필드
공통 판단 필드 +
- `plans`: 원소마다 `{"case_ref": Ref, "obligation_id", "planned_scope": ScopeKey, "expected": {"comparator_id", "value", "unit", "criterion_clause": {"ref": Ref, "clause_id"}, "quote": Quote, "premise_source": "REQUIREMENT"|"ORACLE"|"DEV_RECORD"|"OTHER"}}`
- `runs`: 원소마다 `{"run_ref": Ref, "case_ref": Ref, "actual_target": Target, "actual_scope": ScopeKey, "actual_inputs": object, "checks": [Check], "log_ref": Ref, "content": Content}`
- `upstream_review`: `{"reviewed_ref": Ref(DEV 기록), "verifications": [Verification], "summary"}`
- `vtests`(검증 시험을 작성한 경우): 원소마다 `{"vtest_ref": Ref(VT-…), "obligation_id", "expected": {"value", "criterion_clause": {"ref": Ref, "clause_id"}, "quote": Quote, "premise_source"}, "run_refs": [Ref], "content": Content}`
- `handoff`: 원소마다 `{"obligation_id", "dev_record": Ref, "build": Ref, "runs": [Ref], "vtests": [Ref], "note"}`
- `obligation_judgments`: 의무마다 하나 (verdict: VERIFIED/FAILED/NOT_VERIFIED/UNKNOWN)

{CONTRACT}
