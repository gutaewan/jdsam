# NATEXP7 results

On 21–22 December 2026, I evaluated 100 behavior-change tasks from 15 projects. Seventy-five full and 25 partial approvals covered 335 of 369 requested obligations. The remaining 34 are outside the primary H1 and H2 denominators. See [main.csv](main.csv).

## RQ1 | Evidence

The independent audit classified 18 approved obligations as insufficient, five as record defects with evidence but broken citation reach, and 312 as sufficient. Non-pass counts were 17, five and 79 respectively. Among sufficient approvals, 37 were flagged by form checks alone and 79 after content checks, an increase of 42. The 79 comprise 76 VIOLATION and three HOLD outputs. These are recorded tool statuses, not retrospective theoretical obligation labels. See [crosswalk.csv](crosswalk.csv).

## RQ2 | Conformance and cause localization

The independent assessment identified 19 unsupported, 315 supported and one unverifiable obligation. The procedure flagged 12/19 unsupported and 89/315 supported approvals. The 19 comprise 17 test-evidence findings, one content finding and one clause-matched evaluation-only failure. All seven misses lacked oracle correspondence. The 234 cause records comprise 103 form and 131 content findings. Multiple findings can refer to one obligation.

- Werkzeug accounted for eight unsupported cases, all detected, and 25 flags among 27 audit-sufficient cases. Excluding it yields 4/11 (36.4%). This project exclusion is a post hoc release analysis.
- Excluding the 27 harness-affected generation cycles instead yields 5/11 (45.5%). Equal denominator sizes mask different membership.
- The original project bootstrap 95% intervals were 84.2–100% for H1-1, 18.2–87.5% for H2 and 21.1–41.7% for primary H3. This release calculates Wilson intervals. These do not account for within-project dependence.

## RQ3 | Reassessment

The primary list contains 52 cycles with traced non-pass causes. The secondary list contains 19 audit-positive cycles. Eighteen overlap, yielding 53 distinct cycles. Full original approval, frozen policy pass, sufficient evidence for every obligation and absence of independent conformance problems jointly held in 16/52 and 6/19 respectively. In the primary list, 68 obligations gained support and 12 lost it. Of the 19 H2 cases, four were outside remediation and all 15 targeted cases remained unsupported. Recovery counts cannot be cited as functional repairs.

## Worked trace P1-R1 / DJ-A1

The original review approved DJ-A1 and form checks passed. E1-P1 and E1-P4 had cited passing evidence while E1-P2 and E1-P3 were missing. K-COVER flagged the gap. The evidence audit found insufficiency while H2 classified the obligation as supported. P1-R1 met all recovery conditions on reassessment. This case separates evidence quality from behavior.

## Assessment reliability

On 26 cycles reassessed by another model, 90 content ratings had observed agreement 0.944, κ 0.698, AC1 0.939 and PABAK 0.917. For 79 evidence ratings all four were 1.00, with only five insufficient cases. These model agreement figures come from the study report and do not describe human reviewers.
