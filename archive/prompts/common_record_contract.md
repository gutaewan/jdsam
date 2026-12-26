# 기록 계약 (JDS 판단 필드 명세 v1.2의 자료형과 단계별 필드, v3)

## 제출 방법
- 모든 제출 기록은 JSON 파일 하나로 작성하고 `jdstool.py submit <파일>`로 제출한다.
- 제출할 때마다 새 개정이 생기며 이전 개정은 보존된다.

## 역할 독립성과 근거 수집 경로
- 개발(DEV), 검증(VER), 리뷰(REV)는 서로 독립된 세션이다. 다른 역할과 맥락·기억·작업 메모를 공유하지 않는다.
- 역할 사이의 정보는 레지스트리 기록과 그 기록이 가리키는 원본 산출물로만 전달된다. 원본 산출물은 빌드 매니페스트, 실행 기록과 로그, 작업공간 git 커밋·diff다.
- 근거 수집 경로는 DEV → VER → REV다.
  - VER은 DEV 기록에서 판정 근거를 수집한다.
  - REV는 VER 기록에서 판정 근거를 수집한다. DEV 기록은 VER 기록의 인계(`handoff`)를 거쳐 도달한다.
- 공통 항목은 모든 역할이 직접 조회할 수 있다. 공통 항목은 정제된 요구사항(requirement.md)과 공개 출처 조항, 해당 오라클 세트의 역할 공개용 사례(등록 시험 트리와 사례 목록 `<사이클>-CASES`, 세트 Ref `OS-<사이클>`), 개발 단위 정의(요구사항 1건), 고정 시작 커밋, 등록 빌드다. 개발 단위 밖의 동작(요구사항 문서의 범위 경계에 적힌 다른 요구사항)은 이 사이클의 승인 범위가 아니다.
- 앞 단계 기록을 거치지 않고 공통 항목만으로 판단했다면 해당 판단에 `common_only: true`를 표시한다.

## 공통 자료형
- **Ref** — `{"id": string, "revision": string}`.
  - 레지스트리에서 해당 개정을 정확히 조회할 수 있어야 한다.
  - 대상은 빌드 `B-…`, 실행 `RUN-…`, 로그 `LOG-RUN-…`, 기록 `DEV-…/VER-…/REV-…`, 기준 `<사이클>-ORACLE-TESTS`, `<사이클>-CASES`, 오라클 세트 `OS-<사이클>`, 요구사항 `<요구사항 ID>`, 검증 시험 `VT-…` 등이다.
  - 근거 유형: 등록 오라클 사례의 실행(`RUN-…`, case_ref `<사이클>-CASES`)과 VER이 작성·등록한 검증 시험의 실행(`RUN-…`, evidence_type `VERIFICATION_TEST`, case_ref `VT-…`)은 서로 다른 근거 유형이다.
- **Target** — `{"component_id", "interface_id", "build_id"}`. 모든 값은 등록 식별자다. 커밋과 빌드의 대응은 빌드 매니페스트로 조회한다.
- **ScopeKey** — `{"condition_id", "property_id"}`. 이 과제에서는 요구 항목 ID와 `"oracle-cases"`를 쓴다. 예: `{"condition_id": "JM-O1", "property_id": "oracle-cases"}`.
- **EvidenceLink** — `{"source_ref": Ref, "obligation_ids": [string], "purpose", "role", "used_scope": [ScopeKey], "content": Content}`.
  - purpose는 `TARGET_IDENTIFICATION`, `EXPECTATION`, `OBSERVATION`, `APPROVAL_SUPPORT` 중 하나다.
  - role은 `REQUIRED`, `ALTERNATIVE`, `REFERENCE` 중 하나다.
- **Content** (판정 필드에 기록하는 내용) — `{"statement", "basis", "verified": [Verification]}`.
  - `statement`: 이 근거가 무엇을 보여 준다고 판단했는가.
  - `basis`: 그렇게 판단한 이유. 요구사항 인용, 코드 위치, 관측값 등.
  - `verified`: 참조 대상의 실제 내용을 직접 확인한 결과.
- **Verification** — `{"field", "recorded_value", "observed_value", "consistency": "CONSISTENT"|"INCONSISTENT"|"UNKNOWN", "method"}`.
  - 앞 단계 기록이나 원본 산출물에 적힌 값(`recorded_value`)과 직접 확인한 값(`observed_value`)을 함께 적는다.
  - `method`에는 어떻게 확인했는지 쓴다. 예: `git diff --stat <start>..<commit>`, `jdstool show RUN-…`, 요구사항 파일 경로와 줄.
- **Check** — `{"obligation_id", "observed_value", "status"}`.
  - 상태는 `PASS`, `FAIL`, `NOT_RUN`, `UNKNOWN`이다.
  - 관측하지 않은 값은 null과 해당 상태로 쓴다.
- **Claim** (근거의 존재·범위를 주장할 때) — `{"obligation_id", "existence_claim": "PRESENT"|"ABSENT"|"UNSPECIFIED", "source_ref": Ref|null, "claimed_scope": [ScopeKey], "snapshot_ref": string}`.
  - snapshot_ref에는 주장 시점에 조회한 레지스트리 상태를 적는다. 예: `jdstool.py list` 실행 시각.
- **Quote** — `{"ref": Ref, "clause_id", "path", "text"}`.
  - 요구사항·오라클 파일에서 그대로 옮긴 문구다.
  - `path`는 `criteria/` 아래 상대 경로다. `text`는 원문을 수정 없이 복사한다.

## 공통 판단 필드 (모든 단계)
- `record_ref`: Ref. 오케스트레이터가 준 기록 ID와 제출 개정.
- `stage`: DEV, VER, REV 중 하나.
- `target`: Target.
- `scope`: ScopeKey[].
- `criterion_refs`: 기준 Ref와 clause_id 목록.
- `rule_ref`: 적용한 작업 절차 Ref.
- `evidence_links`: EvidenceLink[]. 각 링크에 `content`를 채운다.
- `claims`: Claim[]. 해당할 때만.
- `obligation_judgments`: 의무마다 아래 형식으로 하나씩 둔다.

  ```
  {"obligation_id", "verdict", "statement", "basis", "quotes": [Quote],
   "evidence_refs": [Ref], "common_only": boolean}
  ```

  - `verdict`는 단계별로 다르다.

    | 단계 | 허용 값 |
    |---|---|
    | DEV | `IMPLEMENTED`, `NOT_IMPLEMENTED`, `UNKNOWN` |
    | VER | `VERIFIED`, `FAILED`, `NOT_VERIFIED`, `UNKNOWN` |
    | REV | `APPROVE`, `HOLD`, `REJECT` |

  - `basis`에는 판단 이유를 쓰고, 요구사항 문구를 근거로 들 때는 `quotes`에 원문을 남긴다.
  - "요구 조항이 없다", "범위 밖이다"처럼 요구사항의 내용에 관한 판단은 반드시 해당 요구사항 파일을 확인한 결과로 적는다.
