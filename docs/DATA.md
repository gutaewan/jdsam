# Data dictionary and reproducibility

Join on cycle and obligation, an obligation identifier within a cycle. CSVs use UTF-8. Blank fields denote absent or inapplicable values. Explicit unknown states remain strings.

|CSV|Meaning|
|---|---|
|cycles|Project, repo, ticket, counts, upstream base, workspace revision and reference fix. tmp and guard indicate generation exposure or ID filter effects. h3_tmp indicates later exposure. source_sha256 identifies the private analysis file.|
|obligations|E expected behavior, M maintained behavior. Oracle coverage is full/partial/none. exists and cited are independent audit fields. form and full are tool outcomes. h1 and h2 are archived classifications. Primary analysis uses approved=1.|
|coordinates|Eighteen states per obligation. C denotes form checks and K denotes content checks.|
|paths|Enumerated K-COVER paths with cited runs. Blank covered_by and missing=1 indicate a gap. Obligations without path lists do not automatically pass.|
|causes|One linked cause per row. Use layer, responsible, field_path and class to trace findings.|
|recovery|Distinct remediation cycles. list1 is the audit set, list2 the primary set. before/after capture composite approval. jds_outcome captures tool-level recovery.|
|freeze|Selected freeze records. current is the local source digest before path normalization. SHA256SUMS covers the release itself.|

## Computation

scripts/reproduce.py reads archived labels and recalculates counts, form and content comparisons, strata, cause counts and sensitivity tables. NA denotes zero denominator. Compare generated with results. Cause localization does not estimate causal effects. H2-hold counts all non-passes among supported obligations. Each sensitivity row applies only its named exclusions. Additional cross-tabs were calculated for this release unless otherwise specified.

## Environment and limits

The run records identify Windows, Claude Code CLI 2.1.283 headless, claude-sonnet-5-5 for DEV, VER, REV and primary evaluations, and claude-opus-5-5 for reassessment. Unlogged decoding settings were not imputed. The pre/post split assumes 2026-06-30. Reaggregation is offline. Full repositories, agent transcripts, evaluation-only assets, all decision inputs and the original environment are omitted, so generation and semantic evaluation cannot be rerun from this package. The archive/implementation listings are for source inspection only.
