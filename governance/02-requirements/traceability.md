# Traceability
Canonical traceability is `12-machine-readable/traceability-graph.json`. The required chain is:
`RESEARCH/LESSON → REQUIREMENT → TD → COMPONENT/REPOSITORY → PHASE → TEST → GATE → EVIDENCE`.
Validators reject orphaned requirements, proof-required TDs without gates, phases without requirements/completion criteria, gates without owning tests/phases, controlled forks without update policies and critical risks without mitigation/proof.

## Reading the 2026-12-12 reconciliation

The [per-ID view](../13-reports/product-reconciliation.csv) uses the original graph and the current supplement in the [register](../12-machine-readable/requirements.yaml). Look up the original ID, then its decision and phase files. Planned tests come from each linked phase. Historical PHASE-000 test names are provenance only. Current authorization stays in PROJECT_STATE and the active phase. A phase test list describes scope and cannot establish per-ID execution.

The graph retains every original edge. Two additive edge types carry the v0.4 audit. A source_neighbor edge links an AKT, ERG or DA passage to a cited original ID. A proposed_proof edge records a technical cross-reference from a requirement to a phase whose test covers a gap. These edges grant no new requirement, phase permission or gate result. DA-019/020/021 have no direct requirement IDs. Read those native research proposals with ERG-001 and TD-024. The [current supplement view](current-clarifications.md) includes those cases.

Inspected paths and inventory subjects locate relevant component surfaces and local Git snapshots. A README is a contract pointer. The absence claim is limited to the enumerated component trees at the audit date. Non-runtime items remain individually unverified unless a specific partial observation is recorded. Source row digests use SHA-256 over compact sorted-key UTF-8 JSON with literal Unicode. SOURCE-READBACK uses its separately declared serialization. A changed input requires fresh evidence.

Run python -B docs/scripts/product_scope.py from the root to check the graph, original data and generated files. Use the --write-views option for intentional regeneration and rerun the check. It requires the local dd902786 Git objects.
