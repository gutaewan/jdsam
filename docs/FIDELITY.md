# Fidelity of execution to v06

## Assessment

The protocol specifies a non-intervening generation phase followed by independent evaluation and JDS analysis of the same S0. Line references below follow the supplied v06 text. Instructions, observed execution and interpretation are rated separately. No numerical fidelity score is assigned to unobserved work.

|v06 lines|Assessment|Evidence and consequence|
|---|---|---|
|29–76 Generation and analysis|Aligned|DEV, VER and REV records precede B1 and B2. Both assess the same initial record. v06 specifies precedence over conflicting integrated instructions. Preserve the original decisions.|
|52–76 Inputs|Qualified|Field v1.2 and the decision matrix are named inputs. A DOCX counterpart was available for the referenced model v03.md. Byte equivalence is unverified. S-COVER extends the earlier definition.|
|77–144 Projects|Aligned with exceptions|All 15 projects retained. Backports were allowed for P3 and P2-R7 when default-branch builds failed. Upstream and workspace SHAs are distinct.|
|145–217 Refinement and oracles|Partial|Two model assessors checked fidelity. The first P5-R1 transcript was overwritten and partially recovered. P5-R7 and P2-R6 lack evaluation-only tests. Missing tests do not imply a pass.|
|218–268 Size and freeze|Aligned|At a cap of six, 11.41 expected H2 cases fell short of 13. A cap of seven yielded 13.28. All 100 cycles were confirmatory. The 109 weak-oracle obligations and 57 weak-stratum cycles use different units.|
|269–377 Roles and isolation|Deviation|Role sessions were separated. Shared temporary files exposed ten generation and two remediation cycles to other work. Twenty-two cycles encountered false ID rejections. The generation union contains 27 cycles.|
|378–423 B1|Qualified|All 12 calibration copies were detected and kept outside natural occurrence counts. Separate sessions still share model-family risks.|
|424–464 B2|Bounded implementation|Ten C and eight K coordinates were recorded. C4 and C6 are outside the required form list. Only US appeared in the structural tags. Content findings cannot be equated with structural tags.|
|465–515 B3|Reporting change|Both remediation lists and all four conditions were retained. The original testing plan and thresholds remain archived. This release reports counts and intervals. Five H1-2 cases fall below the minimum of ten.|
|516–577 Records|Partial release|The pre/post path and hash inventories agreed for 24,837 entries. This does not reauthenticate every current file. Of 148 selected current files, run_batch.py and DEVIATIONS.md differed. See B-D3 and the updated deviation log.|
|RQ4|Outside v06|External practitioner review is separate. Model agreement cannot establish practitioner agreement.|

## Boundaries of interpretation

1. The initial specification assumes semantically valid inputs to a deterministic decision layer. The implementation used separate model judgments for semantic comparisons. Repeating rule aggregation on fixed inputs differs from regenerating those judgments.
2. H1 concerns existence and citation reach. H2 concerns independently assessed conformance. The test-evidence layer accounts for 17 of 19 H2 problems. A reproduced behavioral defect cannot be inferred in every case.
3. Conditioning on initial approval makes original detection zero by definition. These are conditional additional findings, not a general comparison of two independent review systems.
4. H1-1 met the original criteria. The Wilson lower bounds for H2 (0.410) and primary H3 (0.199) missed 0.5 and 0.2 respectively. Reporting estimates preserves these qualifications. Internal freezes do not establish external registration.
5. An author-defined policy and shared model family may induce common assumptions. Separate evaluators, programmatic rules and held-out tests mitigate only some of that risk.

See the [original v06](../specification/original/JDS_Natural_Occurrence_Experiment_Prompt_v06.md) and [deviation log](../archive/protocol/DEVIATIONS.md).
