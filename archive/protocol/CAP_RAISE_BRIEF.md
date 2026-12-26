# Cap raise 6 → 7 (prompt v06, 준비 3 "상한까지 채워도 기대 분모가 모자라면")

Expected-denominator check on the cap-6 run list (`protocol/expected_denominator.json`): 86 cycles, 317 obligations, expected H1 14.3 (target 13, met), expected H2 11.4 (target 13, **not met**). Per v06, the cap of **every** project is raised together by 1 (6 → 7), before generation.

## What each project agent does
1. **Next requirement = the first entry of the ordered `"reserve"` in your `P<n>_selection.json`** (the seeded order of the pre-registered draw). Do not pick a different one.
   - Stratification check: at cap 7 the weak target is ceil(0.4 × 7) = 3 chosen requirements with ≥ 1 E obligation of public coverage `partial`. If your chosen six already contain ≥ 3 weak (or every weak candidate is already chosen), simply take reserve[0]. Otherwise take the first weak candidate in reserve order.
   - Fully draft it now with exactly the same rules as before (brief steps 1.2–1.6, v06 scope sources including fix PR review, merge title, release note). If full drafting changes its stratum, record it; if it changes which candidate the rule picks, apply the rule mechanically and record both.
   - If it turns out not eligible (no executable oracle, start state already passes, etc.), record the reason and move to the next reserve entry.
2. **Cycle id = P<n>-R7.** Requirement id continues your numbering (e.g. SY-R7). R-numbering of the existing six does not change.
3. Write config, reqsrc, preprocess files, acceptance tests, and run the precheck (no outer timeout; the precheck waits for a shared slot). Verdict must be OK.
4. Update `P<n>_selection.json`: add a `"cap_raise"` entry `{ "cap": 7, "taken": <id>, "rule": ..., "skipped": [...], "remaining_reserve": [...] }`.
5. Do not run the fidelity checker (the orchestrator runs both checkers).
6. Same constraints as before: 0 GitHub REST API calls unless unavoidable (shared limit ~60/h machine-wide), HTML pages with User-Agent `jds-experiment-client`, no framework changes, no changes to jds_v2–v6, only stop your own processes.

## P2 (pandas) only
P2 has no default-branch reserve. Under deviation P0-D1 (`protocol/PHASE0_NOTES.md`), a release-branch backport of a default-branch bug fix is allowed when no default-branch parent can be built.
- List the eligible backport candidates (cherry-picks of main BUG/REGR fixes whose parent matches a released cp314 win wheel exactly; same eligibility rules), classify strata, then take the next one with the pre-registered rule: `rng = random.Random(20261215)`, `order = rng.sample(sorted(eligible_backport_ids), len(eligible_backport_ids))`, take order[0] (if P2 already has < 3 weak, take the first weak in `order`). Record the list, strata and order as the P2 backport reserve.

## P10 (etcd-raft)
No candidates left; stays at 2 (rule 4: a project whose candidates are exhausted stops at that cap).

## Report
CID, requirement summary, fix/start commits, dates and learning stratum, tickets, clauses, items (cases, coverage, start state), eval-only items, stratum, precheck verdict, and any reserve entries skipped with reasons.
