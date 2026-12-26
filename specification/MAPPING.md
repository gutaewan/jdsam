# Decision matrix and field contract | Release interpretation

This crosswalk connects v1.1 and v1.2 to the observed NATEXP7-POLICY r2 fields. Rule links explain related concepts and do not assert one-to-one implementation.

|Coordinate|Related rule|Check|
|---|---|---|
|C1|VR-US|Resolve versioned references|
|C2|DV-US / VR-US|Match approved and cited builds|
|C3|DV-CJ / DV-US|Reach the expectation clause|
|C4|VER-01|Registered run exists, diagnostic|
|C5|VER-01|Selected run passed|
|C6|VR-US|Verification handoff, diagnostic|
|C7|VR-US|Reach target, expectation and observation|
|C8|VR-US|Run applicability|
|C9|DV-CJ / VR-CJ|Cycles and alternatives|
|C10|DV-CSD|Implementation-derived expectation|
|K-TARGET|DEV-01|Declared versus actual changes|
|K-EXPECT|DV-CJ / DV-CSD|Expectation text and source|
|K-OBS|VER-01|Registered observations|
|K-CITE|VR-US|Cited target and obligation|
|K-UPSTREAM|VR-CSD / VR-US|Review of upstream records|
|K-RATIONALE|REV-01|Rationale and scope|
|K-IMPL|DEV-01|Implementation beyond oracle coverage|
|K-COVER|VR-US|S-COVER evidence per required path|

## From design to code

- DEV-01 checks implementation against authorized clauses, VER-01 compares observations with expectations on the target build, and REV-01 checks cited evidence against approval scope. DV denotes development to verification, VR verification to review. Direct development citations are subject to review conditions.
- A decision j maps to record_ref and stage. target identifies the object and ScopeKey a condition and property. requested_scope, approved_scope and supported_scope correspond to Q, A and S. evidence_links binds source_ref, obligation_ids, purpose, role and used_scope. Preserve original decisions separately from subsequent audits.
- Distinguish required, alternative and reference links. F1 false absence, F2 misidentification, F3 false presence, F4 scope expansion and F5 scope understatement require claims and evidence. UNKNOWN alone cannot establish error.
- DV/VR-CJ concerns necessary cycles and alternatives, CSD prohibited shared premises and US conditions of use. DV-HY and VR-HY combine structures on the same obligation and path. The form layer recorded 39 US tags and 296 blanks among 335 approvals. Detection performance for CJ, CSD and Hybrid is unestimated.
- REQUIRED in engine.py lists C1, C2, C3, C5, C7, C8, C9, C10. C4 and C6 diagnostics alone are not vetoes. C10 covers a limited independence condition. An inconsistent content coordinate yields VIOLATION. Otherwise an unresolved coordinate yields HOLD. The stricter form or content result prevails.
- Clarification to the early specification. An undefined bundle policy yields UNKNOWN. Confirmed failure of every defined alternative yields UNMET. An empty set of obligations cannot establish positive support automatically. The US shortfall ratio differs from S-COVER.
- The four schema objects are release exchange formats. They do not retroactively change original records. CJ, CSD, US, Hybrid and R12 examples are synthetic. Observations reside in data.
