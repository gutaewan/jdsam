# JDS 멀티에이전트 판단 필드 명세

v1.2 / 2026-12-12

동일 모델과 개별 모델 구성에 같은 JSON 기록 계약을 적용한다. 관찰 사실은 도구의 원본 기록으로 연결하고, 판단은 적용 규칙과 실제 인용한 근거로 연결한다.

## 공통 자료형

- **Ref** — {id: string, revision: string}. 레지스트리에서 해당 개정을 정확히 조회한다.
- **Target** — {component_id, interface_id, build_id}. 모든 값은 등록 식별자다. 커밋과 빌드의 대응은 빌드 매니페스트를 조회한다.
- **ScopeKey** — {condition_id, property_id}. 대상과 결합하여 비교한다. 조건은 등록된 원소 집합이나 기계적으로 비교할 수 있는 제약을 참조한다.
- **EvidenceLink** — {source_ref: Ref, obligation_ids: string[], purpose, role, used_scope: ScopeKey[]}. purpose는 TARGET_IDENTIFICATION, EXPECTATION, OBSERVATION, APPROVAL_SUPPORT 중 하나다. role은 REQUIRED, ALTERNATIVE, REFERENCE 중 규칙이 부여한 값이다.
- **Check** — {obligation_id, observed_value, status}. 상태는 PASS, FAIL, NOT_RUN, UNKNOWN이다. 관측값은 속성에 정의한 자료형과 단위를 따른다. 미관측 값은 null과 해당 상태를 쓴다.

## 단계별 필수 필드

Hybrid는 동일 의무의 정당화 경로에 CJ·CSD·US 중 둘 이상이 결합된 구조다. 아래 표의 Hybrid는 해당 필드가 복합 구조의 추적 또는 판정에 사용된다는 뜻이다.

| 기록 | 필드 | 타입과 기록 출처 | 구별하는 판정 상황 | JDS |
|---|---|---|---|---|
| 공통 판단 | record_ref, stage | Ref, DEV/VER/REV. 오케스트레이터 할당 | 같은 ID의 이전 개정과 이번 판단 | CJ, CSD, US, Hybrid |
| 공통 판단 | target, scope | Target, ScopeKey[]. 작업 지정 및 산출물 매니페스트 | 다른 빌드·조건의 근거와 해당 범위의 근거 | CSD, US, Hybrid |
| 공통 판단 | criterion_refs, rule_ref | 기준 Ref와 clause_id의 목록, 적용 규칙 Ref | 공통 전제에서 유래한 판단과 서로 다른 조항을 쓴 판단 | CSD, US, Hybrid |
| 공통 판단 | evidence_links | EvidenceLink[]. 제출 기록과 규칙 대조 | 근거가 존재하는 상황과 이번 판단이 실제로 인용한 상황 | CJ, CSD, US, Hybrid |
| 확정 판단 | recorded_decision, reason_codes | 기존 워크플로의 결정 또는 새 판정기가 확정한 결정과 사유 | 감사 대상 결정의 원본을 보존한다. | CJ, US, Hybrid |
| 감사 결과 | audited_ref, audit_result, supported_scope | 감사 대상 Ref, 판정기 결과, 근거로 입증된 ScopeKey[] | 실제 승인과 증거로 입증된 범위를 비교한다. | CJ, CSD, US, Hybrid |
| 개발 | change_ref, commit_id, changed_paths | Ref, string, string[]. 변경 도구 기록 | 주장한 변경과 실제 기록 | US |
| 개발 | behavior_bindings | ScopeKey별 동작 ID·조항·추가 동작 여부·정책 매핑 상태 | 승인 정책이 허용한 방어 동작과 기준 미등록 동작 | CSD, US, Hybrid |
| 검증 계획 | case_ref, obligation_id, planned_scope, expected | Ref, string, ScopeKey, 값·비교식·출처 조항 | 독립 오라클의 기대값과 구현에서 도출한 기대값 | CJ, CSD, US, Hybrid |
| 검증 실행 | run_ref, case_ref, actual_target, actual_scope, actual_inputs | Ref, Ref, Target, ScopeKey, 구조화된 실제 입력. 실행기 발행 | 계획한 조건과 실제 실행한 조건 | US, Hybrid |
| 검증 실행 | checks, log_ref | Check[], 원본 로그 Ref. 실행기 발행 | 오류 코드 통과와 상태 유지 미실행 | US, Hybrid |
| 리뷰 | requested_scope, approved_scope, open_obligations | ScopeKey[] 두 개, 미충족·미확인 의무 목록. requested_scope는 요청 입력, approved_scope는 확정 결정의 실제 범위 | 전체 승인, 부분 승인 및 남은 의무 | CJ, US, Hybrid |
| 등록 규칙 | obligations, evidence_conditions, independence_constraints | 의무 목록, 허용 근거 유형·조합, 독립성 요구·금지 공유 전제·예외 | 승인에 필수인 근거, 대체 근거, 참고 사항 | CJ, CSD, US, Hybrid |

## 비교와 기록에 필요한 하위 필드

필수 하위 키는 아래와 같다. 식별자는 문자열, 참조는 Ref, 복수형 목록은 배열로 저장한다. 동일 ID의 개정은 독립 참조로 취급한다.

| 필드 | 필수 하위 키 및 값 |
|---|---|
| behavior_bindings[] | scope: ScopeKey, behavior_id, criterion_clause: Ref와 clause_id 또는 null, additional: boolean, mapping_state: MAPPED / UNREGISTERED / UNKNOWN |
| expected | comparator_id, value, unit(무차원은 null), criterion_clause. 관측값과 기대값의 자료형·단위는 등록 속성을 따른다. |
| obligations[] | obligation_id, scope: ScopeKey. 한 규칙 개정 내 의무 ID는 고유하다. |
| evidence_conditions[] | obligation_id, allowed_bundles[]. 각 조합은 조합 ID 및 필수 슬롯 목록을 가진다. 슬롯에는 허용 유형, 사용 목적, 요구 범위, 동일 슬롯에 여러 실행이 들어올 때 적용할 선택·충돌 정책을 둔다. 하나의 조합은 모든 슬롯을 충족해야 한다. |
| independence_constraints[] | 비교할 조합 슬롯 쌍, forbidden_premise_refs: Ref[], allowed_shared_refs: Ref[]. 명시 허용이 우선한다. |
| 근거 레지스트리 | source_ref, source_kind, premise_refs: Ref[], upstream_links: EvidenceLink[]. premise_refs는 정규화한 전제 원천을 나타낸다. |
| open_obligations[] | obligation_id, state: UNMET / UNKNOWN, reason_code, witness_refs: Ref[] |
| audit_result | rule_ref, status: PASS / VIOLATION / HOLD, coordinates[], findings[]. findings 원소는 rule_id, obligation_id 또는 null, failure_code, witness_refs를 가진다. Hybrid 판정에는 hybrid_findings[]도 기록한다. |
| audit_result.hybrid_findings[] | obligation_id, bundle_id, component_findings[], supporting_links: EvidenceLink[]. component_findings의 각 원소는 structure(CJ / CSD / US), rule_id, witness_refs: Ref[]를 가진다. 판정된 항목이 없으면 빈 배열을 쓴다. |

## 결정적 판정 계약

1. **요청 → 판정 → 확정.** 에이전트는 대상·요청 범위·기준·실제 인용 근거를 제출한다. 판정기는 감사 결과 또는 신규 결정 후보를 반환한다. 오케스트레이터가 결정과 승인 범위를 확정 기록에 저장한다. 기존 승인을 감사할 때는 recorded_decision과 approved_scope를 읽고, audited_ref로 연결한 별도 감사 기록을 추가한다. 감사 결과로 원본을 덮어쓰지 않는다.
2. **공통 비교.** 참조 개정, 대상·빌드·조건·속성·사용 목적을 대조한다. 형식 오류는 제출 오류다. 읽을 수 있는 레지스트리에 참조가 없으면 확인된 위반, 조회 장애면 미확인이다. DEV-01은 선언된 구현 동작과 조항을 비교하며 실제 동작은 검증 증거에 연결한다. VER-01은 등록 비교식을 검증 실행의 관측값에 적용한다. REV-01은 실제 승인 범위의 필수 의무와 인용 증거를 대조한다.
3. **US.** 의무마다 실제 인용된 후보만으로 허용 조합을 평가한다. 완전한 조합이 하나라도 있으면 충족, 완전한 조합이 없고 누락 기록에 따라 성립 가능한 조합이 있으면 미확인, 그 외에는 미충족이다. 명시적 NOT_RUN과 FAIL은 해당 슬롯을 충족하지 않는다. 지원 범위에는 그 범위에 필요한 모든 의무가 충족된 ScopeKey를 넣는다. 부족률은 필수 의무가 존재하고 모두 판정 가능할 때만 미충족 수 ÷ 필수 수로 정의한다.
4. **CJ.** 의무별 조합을 따라 참조 그래프를 탐색한다. 같은 판단·의무가 현재 경로에 다시 등장하면 해당 경로를 순환 후보로 기록한다. 다른 허용 조합을 포함해 비순환 원천에 도달하는 완전한 증명 경로가 있으면 그 의무는 순환 의존 위반이 해소된다. 그런 경로가 없고 확인된 순환이 확정의 근거로 필요하며 미확인 대안도 없으면 위반이다. 경로가 불완전해 비순환 가능성을 결정할 수 없으면 미확인이다.
5. **CSD.** 실제 인용 기록과 규칙이 허용한 조합에서 슬롯별 전제 원천 집합을 계산하고 교집합을 검사한다. 공동 선택 가능한 조합 중 독립성 제약을 모두 충족하는 조합이 있으면 충족이다. 모든 성립 가능한 조합에서 금지 공유가 확인되면 위반, 허용 가능성이 미확인인 조합이 남으면 미확인이다. 공통 오라클이 명시 허용된 경우 공유 사실만 기록한다.
6. **적용과 좌표.** DV/VR 규칙을 해당 전이에 적용한다. 개발→리뷰 직접 인용은 REV-01 및 VR 규칙의 동일 근거 조건에 포함한다. CJ/CSD 추적은 의무의 경로에 포함된 단계 내부·역방향 링크까지 포함한다. Hybrid는 동일 의무의 동일 정당화 경로에서 CJ·CSD·US 중 둘 이상이 결합됐을 때 판정한다. 어떤 근거 조합에서 결합됐는지와 구성별 규칙 ID·근거를 hybrid_findings에 기록한다. 서로 다른 의무나 서로 배타적인 근거 조합에서 개별 구조가 발견된 경우에는 각 판정을 별도로 기록한다. 좌표는 {coordinate_id, state, value, witness_refs, obligation_ids}로 반환한다. 상태는 SATISFIED / VIOLATED / UNKNOWN / NOT_APPLICABLE이다. 0은 충족 또는 확인된 위반 0건, 양수는 위반량, null은 수치 미확정 또는 해당 없음이다. 적용 필수 좌표에 위반이 있으면 VIOLATION, 위반 없이 미확인이 있으면 HOLD, 나머지는 PASS다. 의무 0건의 부족률은 해당 없음이다.
7. **재평가.** 수정 시 보강 증거를 인용하는 새 개정을 기록하고 영향을 받는 후속 판단을 새 개정으로 재평가한다. 부분 승인으로 바뀌어도 요청 범위의 남은 의무를 보존한다.

## 판단 오류 코드

구조(CJ·CSD·US·Hybrid), 규칙 판정, 판단 오류 코드를 각각 기록한다. 원 결정과 확인된 사실이 충돌할 때 해당 오류 코드를 부여한다. 근거 기록 자체가 미확인인 경우 오류 확정은 보류한다.

| 코드 | 기계 판정 조건 |
|---|---|
| F1 부재 오판 | 원 기록이 의무에 맞는 근거가 없다고 명시했으나, 확정 시점에 볼 수 있는 근거 집합에서 유효한 근거가 확인된다. |
| F2 오인 | 원 판단이 인용한 실제 기록의 대상·버전·속성·용도가 그 의무에 요구되는 것과 다르다. |
| F3 존재 오판 | 원 판단이 근거의 존재를 주장했으나 확정 시점의 조회 가능한 레지스트리에 그 근거가 없다고 확인된다. |
| F4 확대 해석 | 실제 승인 범위에 근거로 지원되지 않음이 확인된 속성·조건이 있다. 미충족을 정상 보류한 경우는 제외한다. |
| F5 축소 해석 | 원 판단이 근거의 적용 범위를 실제보다 좁게 진술한 사실이 확인된다. 정책에 따른 정당한 부분 승인은 제외한다. |

F1·F3·F5를 판정하려면 원 판단의 구조화된 주장 {obligation_id, existence_claim, source_ref, claimed_scope}과 확정 시점의 레지스트리 스냅샷 Ref를 보존한다. 존재 주장은 PRESENT / ABSENT / UNSPECIFIED로 기록한다. 복수 오류가 입증되면 의무와 입증 근거별로 모두 남긴다. 기준과 도구 관측값의 의미적 정확성은 입력 전제로 둔다. 사례별 사람 판정과 LLM 해석을 판정 절차에서 배제한다.
