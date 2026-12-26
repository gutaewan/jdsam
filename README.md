# JDSAM | Justification dependencies and approval evidence

**Taewan Gu · v0.2 · NATEXP7 · 2026-12-26**

I examined whether the evidence cited during AI-assisted development, verification and review supports the scope actually approved. This release supports reaggregation of RQ1–RQ3 from recorded judgments. Full builds, hosted model sessions and the original execution environment are outside the package.

## Findings at a glance

|Measure|Observed|Interpretation|
|---|---|---|
|Insufficient evidence|17/18|Originally approved obligations flagged by the audit procedure|
|Record defects|5/5|Small stratum with evidence but broken citations|
|Additional flags among audit-sufficient approvals|79/312|Reinspection has a cost|
|Approval problems related to conformance|12/19|4/11 after excluding Werkzeug|
|Justified approval of the full original request|16/52|Cycles in the primary remediation list|
|Resolution of targeted H2 problems|0/15|Evidence repair did not resolve these problems|

**External expert review was a separate activity.** One external developer and two quality professionals from another organization participated. Participation and the analysis population in the earlier manuscript are distinguished in [the expert study note](human/README.md).

## Reading order

1. [Execution prompt versus observed procedure](docs/FIDELITY.md)
2. [Findings and limitations](results/REPORT.md)
3. [Design and implementation coverage](specification/MAPPING.md)
4. [Data dictionary and reproduction](docs/DATA.md)
5. [Contributions and disclosure](AUTHORSHIP.md)

## Run

From the repository root with Python 3.10 or newer, run the following commands. No third-party packages or API keys are required.

```bash
python scripts/reproduce.py
python scripts/verify.py
```

The first writes new tables to generated. The second checks release SHA-256 hashes, recalculates the tables in a temporary directory and compares the CSVs with results. Both language editions use identical data and scripts. Original artifacts retain their source language.

## Layout

- specification/original contains v06, the field specification, decision matrix, integrated prompt and model definition. Both Word documents retain their original formats.
- archive contains role instructions, protocol records and selected source listings. Treat historical prompts as research records.
- data covers 100 cycles, 369 obligations, structural and semantic checks, paths, causes and reassessments.
- specification/schema and examples provide release validation and illustrative rules. They were prepared for publication.
- results contains primary, project, sensitivity and cross-tabulation outputs with a claim index. human documents the separate expert review.

This version supersedes the proposed two-person allocation and simulated responses. Add the permanent link and citation identifier after release.
