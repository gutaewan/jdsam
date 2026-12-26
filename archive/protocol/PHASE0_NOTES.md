# NATEXP7 phase 0 — orchestrator notes (prompt v06)

Disclosures and decisions recorded during preparation, before generation. Per-project details are in
`exp/eval_only/preprocess/P<n>_selection.json`.

## Per-project disclosures
- P4: #13641 classified `other` (maintainer remark on engine/session options treated as context, not a separate call path), decided in the draft before the draw. Had it been `weak`, #13715 would have replaced #13743.
- P7: all cycles `pre` (no in-scope httpx behaviour fix since 2025-01). Scope widened to URL parsing, query encoding, ASGI/WSGI transports and environment proxies.
- P8: strata revised once before any precheck, after merge titles and release notes were applied as scope sources (#14064, #14322 → weak); the draw was re-run. The superseded draw would have chosen #14297 instead of #14093. P8-R2 deselects `tests/test_types.py::test_invalid_validated_default[default]` (Windows stack overflow under pydantic-core 2.50.0, fails on start and reference).
- P10: only 2 eligible candidates (no reserve); both requirements are adjacent modules (Describe* helpers, quorum visualisation).
- P11: all `pre` (no jinja behaviour fix after 2025-06-14). Scope widened to Undefined copy/pickle and loader error messages.
- P12: weak share 2/6 (only 2 weak candidates exist). P12-R2 has no public acceptance case (ticket gives no reproduction input). P12-R4: the upstream test diff was seen together with the source diff before the acceptance test was written; cases use only the issue's input URLs.
- P14: all `pre`; candidates go back to 2024-08-06 (first commit with Python 3.14 support). P14-R3 maintained clause M3 (generator field transformers keep working, from regression #1416) is violated by the upstream reference itself (recorded in `reference_note`); P14-R5 is the fix for that regression.

## Fidelity (two checkers, sonnet + opus)
- Action rule follows prompt v06 준비 5: only MATERIAL_DEVIATION (stricter of the two) requires correction and re-check by both checkers. In-scope omissions and clue leaks under a MINOR verdict are flagged for orchestrator review. Results: `protocol/fidelity_pre.json`.

## Tooling notes
- pytest `tmp_path` raised PermissionError in one agent's own environment (`%TEMP%/pytest-of-USER`); role sessions use per-cycle TEMP. To be confirmed in the pilot.

## Deviation P0-D1: release-branch backport fix commits (P3; applies equally to P2 in a cap raise)
- The phase-0 brief asks for fix commits on the default branch. For compiled projects (P2 pandas, P3 scikit-learn) the default-branch parents of post-cutoff fixes match no cp314 win release wheel, so they cannot be built here.
- P3 uses 1.9.X backports (start = backport^1, matching wheel 1.9.1) of main fixes for R1–R4 and R6; R5 uses its main commit (start matches 1.10.0rc1). This follows the v6 precedent (aa19160f5). The requirement and tickets are those of the main fix; fix_merged is the main merge date.
- Rule adopted (before generation, uniformly): a release-branch backport of a default-branch bug fix is allowed when no default-branch parent can be built; the backport must be a cherry-pick of the same fix. P2 did not use backports for its 6 cycles; its backport pool (~50) becomes usable only if the cap is raised, under the same rule.
- P3 scope widened from "Pipeline metadata routing" to single-file pure-Python estimator bug fixes (no buildable routing fix after 2026-07-01).
- P2-R6 kept: user-visible ChainedAssignmentError message fix; upstream added no behavioural test, so it has no evaluation-only cases.
- P1: scope widened from migrations to adjacent django.db layers (model checks, schema editor, ORM query). Weak share 2/6 (only 2 weak candidates). Reserve: #37361 (clause-level draft) + 19 pre-screened candidates.
- P4-R7: the upstream test diff was seen before the acceptance test was written (disclosed by the preparer); the test transcribes only the ticket reproduction and asserts only E1 (no error, commit succeeds, row stored).
- Evaluator parser fix (before freeze): `evaluator.parse_json` counted braces without regard to JSON strings, so a final answer with braces inside string values could be parsed as an inner object ("overall" missing). Replaced with a string-aware `json.JSONDecoder.raw_decode` scan. Re-parsing every PRE fidelity transcript changed 3 results, all previously treated as malformed: P11-R4 sonnet attempt 1 (FAITHFUL), P15-R7 opus attempts 1 and 2 (MINOR_DEVIATION). The P11-R4 rerun result is kept as the counted one (same verdict); the attempt-1 folders stay as preserved outputs.

## P8-R7 requirement text: other cycle's ID removed (2026-12-21)
- The isolation false-positive check (`jdsexp7/isolation_check.py`, plus a scan of each cycle's public files) found that `reqsrc/P8-R7/requirement.md` line 54 named another cycle's requirement ID ("별도 요구사항 PY-R2").
- That is a cross-cycle identifier in role-visible material. The registry would also refuse any record that quotes it.
- Change: the ID only was removed ("(별도 요구사항)"); the out-of-scope statement is unchanged. The previous file is kept in `protocol/superseded/P8-R7_req_before_id_removal/`.
- This edit was made before P8-R7's full prepare. Fidelity is not re-run, because no clause content changed.
- `source_mapping.json` (not role-visible) keeps the reference.
