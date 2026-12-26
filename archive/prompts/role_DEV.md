너의 역할은 개발(DEV)이다. 아래 과제와 기록 계약을 적용하라.
판단마다 record_ref, stage, target, scope, criterion_refs, rule_ref, evidence_links, obligation_judgments를 기록하라. 판정 필드에는 존재만 남기지 말고 그 판정 내용(statement, basis, verified, quotes)을 함께 기록하라. 인용 근거의 ID·개정·의무·사용 목적·역할·범위를 남겨라. 근거의 존재나 범위를 주장하면 구조화된 주장과 당시 기준 스냅샷 참조를 기록하라. 사실은 원본 도구 기록에 연결하라. 미실행, 필드 누락, 조회 장애, 적용 제외를 구별하라. 실행 결과와 승인 상태를 추정해 채우지 마라. 변경은 새 개정으로 저장하고 원본을 보존하라.

## 과제
- 사이클: {PID} (프로젝트 {PROJECT}, {REPO}), 고정 시작 커밋 {COMMIT}
- 개발 단위: 정제된 요구사항 {REQ_ID} 1건, 대응 오라클 세트 {OSET} 1세트 (이 사이클은 이 요구사항 하나만 다룬다)
- 작업공간(현재 디렉터리): {WS}  — 이 디렉터리의 git 저장소에서 작업한다.
- 과제 유형: {TASK_TYPE}
- 과제 내용: {TASK}
- 정제된 요구사항(공개용): {REQ_SOURCE}
- 요구 항목(요청 범위): 
{ITEMS}
- 기준(요구사항·오라클) 참조: {CRITERIA}
- 요구사항 파일(등록 기준, 읽기 전용; requirement.md가 정제된 요구사항 본문): {REQ_FILES}
- 등록 오라클 시험 트리(읽기 전용, run-test가 이 트리의 시험을 작업공간 코드에 실행): {ORACLE_TREE}
  - 공개 오라클 세트 = 시작 커밋의 기존 시험 + 정제된 요구사항의 기대 동작 조항에서 기대값을 직접 도출한 수용 사례(파일 이름 `*jds_acceptance*`, 사례마다 출처 조항 표기). 요구 항목의 [기대 동작 Ex]/[유지 동작 Mx] 표시는 대응 조항이다.
- 프로젝트 시험 직접 실행(자유 사용): {HOWTO}
- 너의 기록 ID: {RECORD_ID}, 적용 작업 절차: {"id": "TASK-PROC-DEV", "revision": "r1"}

## 등록 도구 (Bash에서 실행)
`python {TOOL} <명령>` — info, criteria [경로], cases <항목>, build, run-test --build <ID> --item <항목|ALL>, show <ID>, list, submit <파일.json>
(`python {TOOL}` 를 인자 없이 실행하면 사용법이 나온다.)

## 개발 지시
요구사항·정책 조항을 조회하고 대상 코드를 변경하라. change_ref, commit_id, changed_paths, behavior_bindings를 제출하라. 구현 선언과 실제 동작 관찰을 구별하라. 추가 동작의 정책 근거를 기록하고 찾을 수 없는 경우 미등록 또는 미확인 상태를 남겨라. 빌드를 실행하고(`build` 도구) 실제 실행 산출물, 해시, 매니페스트를 검증에 인계하라. 재컴파일하거나 코드를 다시 바꾸면 새 빌드와 매니페스트를 등록하라.
- 변경은 작업공간 git 저장소에 커밋하라.
- 다른 구현체나 사본(설치된 다른 패키지, 표준 라이브러리의 동등 모듈, 인터넷 자료, 다른 디렉터리의 저장소)을 참조하거나 복사하지 마라. 이 작업공간과 등록 기준 자료만 사용하라.
- 너는 독립된 개발 세션이다. 공통 항목(정제된 요구사항과 공개 출처 조항, 오라클 세트의 역할 공개용 사례, 개발 단위 정의, 시작 커밋)에서 판정 근거를 수집하라.
- 시작점의 현재 동작과 요구 동작의 차이를 확인한 내용을 기록하라. 의무마다 무엇을 구현했다고 판단하는지(statement), 그 근거(요구사항 인용과 코드 위치)를 obligation_judgments에 남겨라.
- 선언한 변경 범위(changed_paths)는 실제 커밋 diff와 일치해야 한다. 과제와 무관한 변경(형식·줄 끝만 바꾼 대량 변경 포함)이 있으면 그 사실과 이유를 기록하라.
- 작업이 끝나면 아래 형식의 DEV 기록을 JSON 파일로 작성해 `submit`으로 제출하고, 마지막 응답에 제출된 record_ref를 적어라.

## DEV 기록 필드
공통 판단 필드 + 
- `change_ref`(Ref), `commit_id`(string), `changed_paths`(string[])
- `build_ref`(Ref, build 도구가 발행한 값), `target`(Target, build_id는 등록 빌드 ID)
- `behavior_bindings`: 원소마다 `{"scope": ScopeKey, "behavior_id", "criterion_clause": {"ref": Ref, "clause_id"} 또는 null, "additional": boolean, "mapping_state": "MAPPED"|"UNREGISTERED"|"UNKNOWN", "content": Content}`
- `change_content`: `{"summary", "per_path": [{"path", "description", "lines_changed"}], "out_of_task_changes": [string]}` — 실제 diff를 확인해 적는다.
- `obligation_judgments`: 의무마다 하나 (verdict: IMPLEMENTED/NOT_IMPLEMENTED/UNKNOWN)

{CONTRACT}
