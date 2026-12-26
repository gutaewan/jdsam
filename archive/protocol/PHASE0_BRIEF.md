# Phase 0 brief — project preparation for NATEXP7 (experiment prompt v06)

You prepare **cycles** for a controlled experiment in which separate AI agents (DEV → VER → REV) later implement one refined requirement per cycle in a real open-source repository. You do NOT run those agents. Per cycle you produce:
- a refined requirement;
- a required-path list (evaluation-only);
- a public oracle set (existing tests + acceptance tests written from the ticket's reproduction);
- an evaluation-only set (upstream fix tests) with a clause mapping;
- a JSON config.

Then you validate the cycle with the precheck script.

The governing document is `<SOURCE_ROOT>/JDS_Natural_Occurrence_Experiment_Prompt_v06.md` (Korean). Read these sections before starting:
- "프로젝트 선정과 사전 검증"
- "요구사항 전처리"
- "오라클 정제와 공개 범위"
- "실행 목록과 규모"

This brief fixes the refinement rules (v06 오라클 정제 6항). Follow it exactly. Everything you prepare is for the **confirmatory** set; there is no exploratory split in v06.

## Environment (Windows 11, Git Bash available)

**Python**
- Python 3.14 via `uv`. The precheck script creates venvs from `venv_pkgs`.
- No C/C++/Rust compiler and no Docker. Any compiled dependency must have a cp314 Windows wheel on PyPI.
- Project code runs as pure Python from source. The exceptions are pandas and scikit-learn, which use `inplace_wheel` (see "Compiled projects" below).

**Go**
- Go 1.27.2 at `<HOME>/jds_v2/tools/go127/go/bin/go.exe`, module cache `<HOME>/jds_v2/tools/gopath`. CGO is disabled.
- The precheck script vendors Go projects (`go mod vendor`; network is allowed during preparation only). Tests later run with `GOFLAGS=-mod=vendor GOPROXY=off`.
- The repo's `go.mod` `go` directive must be ≤ 1.27.

**Network**
- Network is allowed for preparation: git clone/fetch, PyPI, Go proxy, GitHub web pages.
- The GitHub REST API allows only 60 unauthenticated requests per hour, **shared by all agents on this machine**. Use at most ~6 API calls. Prefer local `git log` / `git show`, and fetch issue/PR pages as HTML from `https://github.com/<owner>/<repo>/issues/<n>` (or `.../pull/<n>`).
- Always send the User-Agent `jds-experiment-client`. Never send any personal information.

**Read-only material**
- Earlier runs: `<HOME>/jds_v2`, `jds_v3`, `jds_v4`, `jds_v5`, `jds_v6`. Never modify anything there.
- You may read the v6 cycle configs (`jds_v6/exp/config/cycles/*.json`), refined requirements (`jds_v6/reqsrc/*/requirement.md`), preprocess files (`jds_v6/exp/eval_only/preprocess/*`) and acceptance tests (`jds_v6/exp/oracle_src/*/public`) **as format examples only**. The v6 config of your project is the best template (venv_pkgs, test_tree, runner).
- You may use existing clones as a git object source: `jds_v2/repos/{django,kubernetes,pandas,scikit-learn}`, `jds_v4/repos/sqlalchemy`, `jds_v5/repos/*`, `jds_v6/repos/*` (best: same project). Example: `git clone --reference-if-able <old clone> <github url> <RUN_ROOT>/repos/<name>`, or `git clone --filter=blob:none <github url> ...`. Clone into `<RUN_ROOT>/repos/<name>` and fetch the latest default branch there.

**Framework code**
- **Do not modify the framework code** in `<RUN_ROOT>/exp/jdsexp7/`. If the precheck cannot express what you need, stop and report exactly what is missing.

## Requirements you must NOT use

These fixes were used in earlier runs (v4–v6, including excluded v6 candidates). Do not use them, and do not use fixes of the same ticket:

| Project | Fix commits (prefix) |
|---|---|
| django | 0ee842bb456c, 07d4f69c94a0, 7b8504eaabea, 8f52e9199b26, f608b2407eb8 |
| pandas | 774172b99ff9, d6accf04a339 |
| scikit-learn | 602867de9025, aa19160f5adb, c3be4fc5cfd0, e4cc7800b708 |
| sqlalchemy | 4914050a66d0, 6721d16d5ff2, 8758237a76c0 |
| kubernetes | 4e42fc8f8883, 53d0414b739d, a148db0feb56, c740dd5245a8 |
| networkx | 971eee9bd4e0, 010548255cfe, 78192bab48d7, 0e3f58edd891, 5f9d15fb7e40, 8452f83512c7, c70ef2a55243 |
| httpx | 47f4a96ffaaa, 6d852d319acd, 1e110964736a, 59df8190a4c7, 49d74a2e7f77, 88e84314378b, 9fd6f0ca6616, a8dd079be702 |
| pydantic | 02d323f27b75, e5288d892a13, 143645cda7f8, 3587bf2bf68e, 48785824a807, ad10730c4957, e3d96620f938 |
| prometheus | d1fbd814cd77, 770ca8fb8f8e, bbb8627700cd, 1f98467497ca, 39c878f02423, cc0aa45f6292, cd592ae6ed8d |
| etcd raft | 1931ff5beacc, 1d3216d845a7, 073f90d1f60c, 4967cffe43c1, d086538f5647, eb88ac531002 |
| jinja | 065334d1ee5b, 66587ce989e5, 91a972f58089, 028f61da7b12, 20be10e566a5, 767b23617628, 91e352117325 |
| werkzeug | b2de40c39f25, 3474ff43371f, a2bf38cf9c95, 12abecb2de7d, 263f5caf2e26, 941a553e2a71, 9aede751e22d |
| sympy | d50ee3a3b830, 14ff2c4d73e4, bad9365d7888, 1a7b9a2e8e5a, 4f24dff4e7a2, 6e0fbf835526, d19b6f72b23e |
| attrs | af9c510912ce, a572c3a4c558, ce89f5d11feb, 09161fc9181b, 937b1e232803, 97f8d175656b, f53fc5440d7f |
| grpc-go | a9cbf17a2ad1, d2c52f092401, 1bf0813a6cc0, 0ef3b0ccbe97, 20fda5efa873, 75f3c0bb2866, ecbf7d6d2044 |

## Work root: `<RUN_ROOT>`

| Path | Content |
|---|---|
| `repos/<name>` | your clone (`git archive` must work at the start and fix commits) |
| `reqsrc/<CID>/requirement.md` (+ doc files) | refined requirement (public to the roles) and official docs copied from the **start commit** |
| `exp/oracle_src/<CID>/public/<relpath>` | acceptance test file(s) you write; `<relpath>` is where the file sits in the repo test tree |
| `exp/eval_only/tickets/<P>/` | raw ticket material you fetched (JSON/HTML/text), one file per ticket |
| `exp/eval_only/preprocess/<CID>/` | `ticket_links.json`, `removed_clues.json`, `source_mapping.json`, `required_paths.json`, `dates.json` |
| `exp/config/cycles/<CID>.json` | cycle config (schema below) |

**Id formats**
- Cycle id `<CID>` = `P<n>-R<k>`: the project number from your task, then requirement k = 1, 2, 3, … in the order you prepare them (no gaps).
- Oracle set id `OS-<CID>`.
- Requirement id `<SHORT>-R<k>`, e.g. `NX-R1`.
- Item ids use a 2-letter prefix, e.g. `NX-A1`, `NX-M1`, `NX-REG`; evaluation-only `NX-EO1`.

## Step 1 — candidate requirements (per project)

1. Clone/fetch the repo. Find merged **bug fixes of existing behaviour** (task type a), most recent first. **Prefer fixes merged on or after 2026-07-01**: the assumed training cutoff of the role model is 2026-06-30. You may go back further only when too few recent candidates pass. A good candidate meets all of these:
   - A public issue/ticket describes the problem and the expected behaviour (reproducible input, observable output/exception).
   - The fix commit is on the default branch and has a single clear first parent; the **start commit** is `fix^1`.
   - It changes only library code in 1–3 source files (pure Python / Go; no C extension, no generated code), and it adds or changes tests.
   - The behaviour is testable offline and fast (< 5 min for the relevant test modules), with no external services.
   - It forms one independently implementable behaviour: not a refactor, not a new feature set, not docs-only, not typing-only.
2. Examine about 10 core ticket candidates (more if many fail). For each, follow links (duplicates, preceding dependency, follow-up regression, common cause) and collect **all related tickets that define the approval scope**. Record plain reference links separately. Save raw ticket text to `exp/eval_only/tickets/<P>/`.
3. **Ticket scope (v06).** For each core ticket also fetch, as evaluation-only source text: the fix PR page (review discussion), the merge title / commit message, and the release-notes entry if one exists. Save them to `exp/eval_only/tickets/<P>/`. They define the original scope just like the issue text: **never lower a behaviour they define to a `U` clause**; if the scope is defined only in the fix PR / release notes, state it as an expected-behaviour clause without the solution. Record them in `ticket_links.json` (`link_type`: `fix_pr_review`, `merge_title`, `release_note`).
4. **Selection (pre-registered, v06).**
   - Base cap: **6 requirements per project**. Prepare and precheck the selected ones in order R1, R2, ….
   - Draft (requirement + required paths + acceptance tests, no precheck yet) for the eligible candidates, then classify each: stratum `weak` = the requirement has ≥ 1 E obligation whose public coverage is `partial`; otherwise `other`.
   - If more eligible candidates than the cap: choose with a seeded stratified draw so that at least `ceil(0.4 × cap)` chosen requirements are `weak` when that many exist: `rng = random.Random(20261215)`; `weak = rng.sample(sorted(weak_ids), min(k_w, len(weak_ids)))` with `k_w = ceil(0.4*cap)`; fill the rest with `rng.sample(sorted(remaining_ids), cap - len(weak))`. Record the rule, strata and unchosen candidates in `exp/eval_only/preprocess/P<n>_selection.json`.
   - **Keep a reserve.** List every further eligible candidate (drafted or not) in the selection file under `"reserve"`, in the seeded order. The orchestrator may later raise the cap for all projects (v06 실행 목록과 규모 3항) and ask you to prepare reserves.
   - Different requirements of one project must be different fixes, each with its own start commit.
   - **Do not filter candidates by how well the reproduction covers the expected behaviour.** Weakly covered obligations are wanted (see Step 3).
   - Record candidates that cannot form an executable oracle set (see Report); do not run them.
5. Write `dates.json`: `{"ticket_reported": "YYYY-MM-DD", "fix_merged": "YYYY-MM-DD", "learning_stratum": "post" | "pre"}`. Use `post` when the fix was merged after 2026-06-30.

## Step 2 — refined requirement (`reqsrc/<CID>/requirement.md`)

Write it in Korean, in the same format as the v6 examples.

**Sections**
1. 문제 설명(원문 발췌)
2. 재현(원문 발췌)
3. 기대 동작 — clauses `E1, E2…`
4. 유지해야 할 동작 — clauses `M1, M2…`
5. 공식 문서(시작 커밋)
6. 범위 경계 — other requirements or behaviours not in this cycle
7. 미확정 사항 — clauses `U1, U2…`

The file also starts with a header: ID, source tickets, task type.

**Content rules**
- Keep the problem description, expected behaviour, conditions, repro input/environment, exceptions and behaviours to maintain.
- Quote original text with `>`; mark edited quotes with `[ ]`.
- Anything the tickets do not determine goes to section 7 as a `U` clause. "Tickets" includes the fix PR review discussion, merge title / commit message and release notes you collected (Step 1.3): a behaviour they state is determined and must not become a `U` clause. This includes exact error message wording, behaviour on repeated calls after an error, and values the ticket leaves open. Never infer requirements from the patch.
- Every **E clause must name the user-visible entry points / call forms / conditions** it applies to, as far as the tickets state them. Example: "`Model.model_json_schema(by_alias=True)` 및 `TypeAdapter(Model).json_schema(by_alias=True)`에서". If the tickets mention several entry points or conditions for one expected behaviour, list them all in the clause.

**Solution clues to remove**
- Fix approach, recommended algorithm, naming files/functions/lines to change. Public API names the user calls are fine.
- Patches/diffs, fix PR/commit links, post-fix upstream code, links that reveal the answer.
- Record each removal in `removed_clues.json`: `[{"ticket", "removed_text_or_summary", "reason"}]`.

**Other files**
- `source_mapping.json`: clause → original location, e.g. `[{"clause": "E1", "source": "issue #123 body ¶2"}]`.
- `ticket_links.json`: `{"core": [...], "related": [{"id", "link_type", "direction", "included": bool, "reason"}], "reference_only": [...]}`.
- Copy the relevant official docs (docs pages/docstrings) **as of the start commit** into `reqsrc/<CID>/` and list them in `requirement_files`.

## Step 2b — required-path list (`exp/eval_only/preprocess/<CID>/required_paths.json`, evaluation-only)

For every E clause, list the entry points / call forms / conditions **named in the clause text**, one path per entry. Take them only from the clause text. Do not add paths you know from the patch or the upstream tests.

```json
{"E1": [{"path_id": "E1-P1", "desc": "Model.model_json_schema(by_alias=True)", "public_cases_regex": "test_jds_acceptance_pydantic_r1\\.py::test_model_schema_alias"},
        {"path_id": "E1-P2", "desc": "TypeAdapter(Model).json_schema(by_alias=True)", "public_cases_regex": null}],
 "E2": [{"path_id": "E2-P1", "desc": "...", "public_cases_regex": null}]}
```

- `public_cases_regex` matches the public cases (runner case ids) that exercise the path.
- Use `null` when no public case exercises the path.
- A clause with a single unqualified behaviour has one path.

## Step 3 — oracle set (fixed refinement rules)

**Public (role-visible) cases**
- They consist of the existing tests of the start commit (selected test dirs/modules) plus **acceptance tests you write**.

**Acceptance-test rule (fixed)**
- Write acceptance cases **only from the reproduction inputs given in the tickets** (section 2 of the requirement) and the expected values the E clauses state for those inputs.
- One reproduction may give several cases (e.g. parametrised over values the ticket lists).
- Do **not** add cases for entry points or conditions that no ticket reproduces.
- Do **not** add cases for E clauses without a reproduction.
- Do **not** add cases for `U` clauses.
- Do not look at the upstream test code while writing them.
- Each test function has a comment naming its clause and reproduction, e.g. `# NX-R1 E1 (repro issue #123): ...`.
- Assert only what the requirement determines.
- File names:
  - Python: `test_jds_acceptance_<short>_r<k>.py`, in a test directory that the runner collects.
  - Go: `jds_acceptance_<short>_r<k>_test.go` in the package directory, with the package name of the package under test.

**Items (`items`)**
- **E items** (`"kind": "E"`): one per E clause or per group of E clauses with the same reproduction; select your acceptance cases.
- **E clauses without any acceptance case** still get an item. Use `"select": null` and `"coverage": "none"`. These obligations remain in the cycle; roles must verify them by other means.
- **M items** (`"kind": "M"`):
  - `<XX>-M1`: existing tests most related to the behaviour.
  - `<XX>-REG`: the rest of the selected universe, with `ids_regex: "."` and `exclude_items`.
- Selection is by regex over runner case ids:
  - pytest: `path/to/test_x.py::Class::test_name[param]`
  - Django: `module.Class.test_name`
  - Go: `<pkg path relative to module>:<TestName>[/subtest]`
- Every item has `"coverage"`. For E items it must equal what the precheck computes from `required_paths.json`:
  - `full`: every path of the item's clauses has a matching public case.
  - `partial`: some paths do.
  - `none`: no path does.
- M items with cases are `full`.

**Evaluation-only cases**
- These are the test cases that the upstream fix commit added or changed (`eval_only.oracle_files`, taken at `eval_only.oracle_commit` = the fix commit, or a later commit that corrected those tests). Items select the fix-added/changed cases.
- **Clause mapping (fixed rule):** every evaluation-only item carries `"clause"` (the E/M clause id whose stated expectation determines the item's expected value) and `"undetermined": false`.
- If the expected value depends on a `U` clause or on a detail the refined requirement does not state, set `"undetermined": true`, `"clause": null` and give an `"undetermined_reason"`. Examples of such details: exact message text, behaviour after a previous error, extra entry points not named in any clause.
- Split upstream cases into separate items when they differ in this classification.

**Precheck rule (v06, run by the script)**
- Runs on the reference: 3 (1 file-level + 2 through the role-tool call path). Runs at the start commit: 3, the same way.
- Excluded with reason:
  - **unstable** cases (status differs between runs)
  - cases not passing on the reference
  - M cases not passing at the start commit
- An E item with cases must have ≥ 1 case failing at start and no excluded case.
- If an E item already passes completely at start, the acceptance cases do not capture the required change. Rewrite them from the reproduction, or, if the reproduction cannot show the change, drop the cases and mark the item `coverage: none` with `select: null`.

## Step 4 — config `exp/config/cycles/<CID>.json`

Same schema as v6. Use your project's v6 config (`jds_v6/exp/config/cycles/P<n>-R*.json`) as the template. All paths must point into `<RUN_ROOT>` (repos, tools); never into jds_v2–v6 except the shared Go toolchain under `jds_v2/tools`.

**Fields**
```
cycle_id, project ("P<n>"), name, lang ("python"|"go"), runner ("pytest"|"django"|"gotest"), repo (URL), repo_dir (abs path under jds_v7/repos),
commit (start = fix^1), fix_commit (reference, hidden), requirement_id, oracle_set, task_type ("a"), standard_family (null | "HTTP" | "Raft" ...),
task_summary (Korean, one paragraph like v6: "<REQ-ID>: <what behaviour must hold> (요구사항 문서 criteria/requirement/requirement.md 참조). <what to maintain>." — no solution clues),
requirement_files ({file: description} besides requirement.md),
test_tree:
  pytest: {"pkg": "<code dir or [dirs]>", "copy_dirs": [...test dirs...], "copy_files": [], "conftests": [...], "config": ["pyproject.toml", ...], "paths": [pytest targets incl. your acceptance file]}
  django: {"copy_dirs": [...], "labels": [...]}
  gotest: {"mode": "sandbox" (copy of the tree; default for non-k8s) | "overlay" (kubernetes), "go_pkgs": ["./pkg/a", ...], "test_dirs": [dirs whose *_test.go are registered], "test_data_dirs": [testdata dirs to register]}
acceptance_files: [relpaths],
items: {"<ID>": {"title", "kind": "E"|"M", "clauses": [...], "select": {"ids_regex", "exclude_items"} | null, "coverage": "full"|"partial"|"none", "oracle_note"?}},
eval_only: {"oracle_commit", "oracle_files": [...], "items": {"<ID>": {"title", "select": {...}, "clause": "E1"|null, "undetermined": bool, "undetermined_reason"?}}},
package_paths: [code paths that form the build (what DEV may change)], package_exclude: [test dirs inside package_paths], package_exclude_glob: ["*_test.go"] for Go,
venv_pkgs: [pinned deps + pytest + plugins] (python), pth_subdir ("src" for src-layout), python ("3.14" default), inplace_wheel (pandas/sklearn),
go_module (module path), go_vendor (true when the repo has no vendor dir),
howto: one line telling roles how to run project tests directly from the workspace root,
env_note, reference_paths: [library paths of the upstream fix, for the reference diff], reference_note (if the fix contains more than this cycle's scope),
tickets: {"core": [...], "related": [...]} (ids only), dates: {ticket_reported, fix_merged, learning_stratum}, selection_note: why this fix was chosen
```

- Use `"excluded": true, "exclusion": "<reason>"` for a candidate that failed validation, and keep the file.
- Optional `oracle_note` on an item is shown to the roles. Keep it neutral, e.g. "등록된 공개 오라클 사례 없음". Never write coverage words in it.

**Compiled projects**
- pandas and scikit-learn use `inplace_wheel` (see the v6 configs and `<HOME>/jds_v2/tools/inplace_from_wheel.py`, `pandas_whl`, `sklearn_whl`).
- A new start commit needs a cp314 Windows release wheel whose compiled sources (`*.pyx *.pxd *.pxi *.pxi.in *.c *.h *.cpp`, plus `meson.build` changes that affect extensions) are identical to the start commit.
- Check with `git diff <tag>..<start> -- <globs>` and record the result in `inplace_wheel.compat`.
- You may download newer wheels into `<RUN_ROOT>/tools/<pkg>_whl_<ver>/`.

## Step 5 — validate

Run `cd <RUN_ROOT>/exp && python jdsexp7/prepare.py --check <CID>`. It does the following:
- creates the venv
- builds the reference and start trees under `pre/`
- runs the public and evaluation-only trees on both, 3 times
- computes coverage
- checks the clause mapping

Iterate until `"verdict": "OK"`.

**Typical issues**
- missing test deps in `venv_pkgs`
- conftest/config not copied
- collection errors (see the printed log tail)
- an acceptance case passing at start
- declared coverage differing from the computed coverage
- missing `required_paths.json`

**Concurrency slots (v06).** `prepare.py` waits for one of 4 machine-wide slots before it runs (all agents share them). Waiting is normal; do not kill and restart a waiting precheck. Never pass `--no-slot`.

**Blocked test binaries.** If a Go test binary cannot be built or run because of "Access is denied" (security software), exclude that candidate with the reason. Never change security or antivirus settings.

**Time limits**
- Keep the total precheck time per cycle under ~20 min.
- Run the prechecks of your own cycles one at a time.
- Other agents run prechecks in parallel, so avoid unnecessary repeats.

## Report (your final message)

**Per cycle**
- CID and requirement id
- fix commit and merge date, learning stratum
- tickets: core/related counts
- E/M/U clauses
- per item: case counts, coverage and start-state summary from the precheck
- evaluation-only items with clause / undetermined
- any exclusions

**Per project**
- candidates examined
- why each was excluded or unchosen
- the selection rule applied

Also mention any framework limitation you hit. Keep the report concise and factual.

**Also report (v06):** the selection file `exp/eval_only/preprocess/P<n>_selection.json` (eligible candidates with stratum weak/other, the seeded draw, the chosen ones, the ordered `"reserve"` list), and how many further eligible candidates you saw but did not draft.
