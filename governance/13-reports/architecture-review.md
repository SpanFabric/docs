# Architecture Review — current product reconciliation, 2026-12-12

## Subject and authority

Builder document/code audit only. Base dd902786d16637eac0ad8c77c86af430c28230c9,
tree ecdbd85df558c534a26be8781a4fc7f99b0547f4, isolated branch
docs/product-scope-v04-gpu-path-20261212. Exact final material/run binding is in the
repository report product-scope-v04-20261212. Five legacy protected mains remain
canonical until an authorized cutover; staged docs/governance is the consolidated
governance route. No legacy WIP was changed. No remote freshness/PR/CI assertion:
this scope inspected local refs, not authenticated hosted state.

PDF v0.4 SHA-256 440ccd64fc6bd68a911fba3b93f719050c8b6c92123d497771544b0fefad0bc5
is durably preserved with all 123 extracted pages and original record snapshots under
verification/reports/product-scope-v04-20261212. MD/CSVs/source ZIP were unavailable;
PDF supplies the permitted alternative. Historical source commands are not authority.
Q24 already compared docs 199cb97099a72fc845ba42625c22d6020dc50452/tree
d967b508cb6f1ddb005cd01f187301314f565248 to kit definitions. That historical text
proof is retained, not transferred to dd902/bootstrap, GPU functionality, CI or acceptance.

## Product chain: definitions versus observed code

The actual staged platform/windows/host directories contain AGENTS.md and README.md.
Read-only inventory of every file in all five legacy HEAD and local main trees is
recorded in CODE-INVENTORY.json in the repository report. Those refs provide
bootstrap/verification infrastructure and definitions; no product UMD/KMD/service/
transport/host/presentation implementation was found in the enumerated trees.
The legacy HEADs differ from local main and some have foreign verification WIP.
Read-only adapter and Vulkan enumeration ran locally. No GPU workload or SpanGPU runtime was executed.

| Transition / producer -> consumer | Concrete inspected files / definition | Implementation and tests actually observed | Boundary still owed |
| --- | --- | --- | --- |
| Local app -> Windows API/adapter | windows/README.md; TD-002, TD-024; original WIN/WDDM/API requirements | No runtime UMD/KMD/DDI/INF in staged or enumerated legacy trees; no unmodified app run | Explicit frontend identity and device owner, adapter coexistence, API feature truth, GPUVA/allocation lifetimes |
| Windows adapter -> client service | windows/README.md; local ABI requirements in canonical register | No ABI/ring/service producer or consumer implementation/run found | Versions, buffer bounds, rights, backpressure, handle generations, kernel/user authority and TDR containment |
| Client -> network -> host session | platform/README.md, host/README.md; PROTO-007/008/013 and session/security requirements | No actual protocol/QUIC peer or authenticated session run found | Mutual auth, negotiated caps, epochs, replay/cancellation, malformed commands AND malicious host replies, session isolation/quotas |
| Host session -> renderer/backend | host/README.md; historical UP-003 subject 2e3264cca7309cc8c435b060672bdda79cc8c1a5 | Historical source/build/reproduce.py and raw/smoke.c only in preserved docs object; not reapplied (migration/up003-handoff.json) | Runtime admission/ABI/source completeness; remote resource budgets, queue/fence ordering and cleanup |
| Renderer -> real GPU/VRAM | Same historical UP-003 baseline; pinned renderer 111a6d89a466f35dad9ed5fd05623aa9edc1db6d | Independent historical rebuilds and CPU-only NO_VIRGL init/cleanup smokes; no GPU context/draw/resource completion run | Real backend/device identity, remote-authoritative VRAM, hardware completion/readback, no software fallback, reset/error behavior |
| Completed remote frame -> local output | windows/README.md; original presentation/compatibility contracts | No frame encoder/return/local Present implementation/run found | Frame identity/order, color/format/latency, display coexistence; virtual monitor/enumeration do not prove this hop |

An upstream API is not an implemented SpanGPU boundary. The UP-003 smoke calls init
with VIRGL_RENDERER_NO_VIRGL, cap-query and cleanup; it does not exercise Neptune
GPU dispatch. Its SDK pin osy/dxvk e3386161a0fd2ae4ea3eaae0f559cf08ee705678 is header-only
configuration, not a proven runtime backend or accepted UP-004. Open UP003-FB-001
(lifecycle history) and UP003-FB-002 (two omitted source symlinks) remain open here.
Current upstream pinned sources show runtime dynamic loading in src/neptune/npt_library.c;
initialization alone is not device creation/completion. See the bounded follow-up below.

## Reconciliation disposition

[All 396 original rows](product-reconciliation.csv) preserve IDs and all 14 fields.
Definition preservation is verified mechanically against the pre-change snapshots;
implementation, runtime tests, independent product evidence and Owner acceptance stay
separate and NOT_VERIFIED/NOT_ESTABLISHED per ID. Bootstrap tests are not assigned
as GPU requirement proof. The table above gives the prioritized product-path file and
runtime observations; the matrix deliberately does not infer a feature from a component
label. 35 invariant records and 43 phase records remain unchanged; no phase is closed.

[Current clarifications](../02-requirements/current-clarifications.md) add AKT-001
as direct vendor/provider requirement (its technical precision is separately attributed
in the source text); AKT-009 is a recommendation, the others derive or reaffirm the core.
No original scope is removed. NVIDIA+AMD wording is broadened to the explicitly open
manufacturer/provider goal. Candidate architecture present-tense/selected wording is
qualified as provisional. The following dated audit records the affected projections.

All 9 ERG,24 DA and 19 DOK observations remain separately recorded in the existing
requirement register, with full source passages and OPEN_DOCUMENTARY status.
In particular DOK-001/003/004 are not silently repaired by inventing phase links;
this next proof adds an explicit current dependency list. DOK-005 cannot weaken
INV-018 or other stronger invariants. DOK-007/008/010/015/018 remain open planning/
architecture/commercial/evidence questions. DA-001 keeps app networking local;
DA-002/DOK-019 preserve conditional automatic/manual rollback, not a universal MUST;
ERG-008 requires host-response validation, not a reproduced bug verdict.
PROTO-007 optional negotiation and conditional OpenGL are preserved; unknown
mandatory semantics reject (PROTO-008), allowed/required/observed remain separate.
No 32/64-bit, HDR/VRR, codec/SLA, live migration, CUDA or anti-cheat promise is invented.

## Exactly one next implementation slice

UP003-R1: source-complete Neptune host D3D11 resource/clear/completion/readback
proof. This is a bounded host GPU proof, not remote Windows E2E or phase closure.
The earliest missing product hop is the Windows frontend, but broad driver work would
prematurely choose architecture. The only existing runtime candidate has never used
its backend; falsifying that prerequisite first informs the frontend choice and avoids
a parallel renderer or new GPU phase. See the [executable follow-up](next-functional-slice.md).

## Builder assumption challenge

Most damaging assumption: treating preserved text or a successful renderer init as
hardware execution. We challenged it by inspecting every candidate runtime path,
raw NO_VIRGL smoke, header-only SDK and source loading behavior, and by leaving all
per-ID product evidence unverified. Separate assertions reject current Acceptance,
architecture selection, documentary findings converted to runtime verdicts and E2E
claims for the next host proof. Missing hardware/runtime access is explicit admission,
not a reason to synthesize PASS. Historical Q24 and bootstrap evidence retain scope.

No existing Bootstrap S/B/C was rebuilt or changed. INIT-FB-002 revalidation remains
separate and pending normal hardware-key reauthentication/fresh review on unchanged
material. Kit-specific suspended gates remain debt; no substitute integration exists.

## Follow-up audit of the actual interfaces · 2026-12-12

The [interface definitions](../03-architecture/interfaces.md) and [boundary ownership records](../12-machine-readable/repository-contracts.yaml) describe required behavior. The [matrix](product-reconciliation.csv) binds each original ID to its exact local subjects, paths, planned tests and gate files. The staged Windows, platform and host surfaces at 9da0b1ccd40282414996ab591b1959a9d8d6e9cc have no product runtime. None of the following product test oracles was executed.

| Boundary and producer → consumer | Contracts and planned tests | Missing observation and failure oracle |
| --- | --- | --- |
| Local process → API/adapter | WIN-002, WDDM-001/005/011, FUNC-008. PHASE-004/005/028, GATE-001/002/012 | Confirm process, normal networking and local GPU remain local during additional adapter selection. Exercise GPUVA allocation, stale handles and device removal. Enumeration alone ends at GATE-001. |
| UMD/KMD → user service | RGPU_DRIVER_ABI, WDDM-002/003/006. PHASE-006 ABI vectors and version skew | Reject invalid sizes and incompatible versions before kernel consumption. Bound concurrent queues and keep network recovery outside KMD. |
| Client service ↔ host session | RGPU_SESSION/TRANSPORT. PHASE-008/024/036 and PROTO-007/008/013 | Reject missing required capabilities and unknown mandatory semantics. Test negotiated optional behavior. Reauthenticate on new epoch, isolate tenants, validate malicious replies and replay under reordering. |
| Resource manager → host decoder | RGPU_OBJECT/RESOURCE/CACHE and RGPU_COMMAND_STREAM. PHASE-009/010/016/017 | Prove command order, range checks, actual remote allocation, budget/OOM, explicit staging and readback. A cache hit cannot prove residency. Gate 003 needs an unmodified sample and a remote frame. |
| Host GPU completion → client timeline | RGPU_BACKEND/FENCE. PHASE-018/019/025/026/027 | Retire each submission once per queue and epoch. Reject late completions and bound ambiguous waits. Stop admission, reclaim resources and invalidate stale IDs after reset, timeout or disconnect. Test TDR containment on recoverable Windows hardware. |
| Frame return → Windows desktop | RGPU_PRESENT, TD-012. PHASE-013/028 and GATE-006/012 | Match frame ID, pixels, resize, loss and local composition with the correct application surface. A separate viewer cannot close the presentation gate. |

The retained docs object 2e3264cca7309cc8c435b060672bdda79cc8c1a5 contains governance/05-upstreams/baselines/UP-003/20261022/raw/smoke.c, reproduce.py and tests/verification/test_up003_baseline.py at the repository test root. The C smoke exercises init, cap lookup and cleanup. The upstream loader, context and decoder are inspection targets for the proposed hardware experiment. The staging registry still identifies both UP-003 and UP-004 as UNPINNED_REQUIRES_BOOTSTRAP. Historical pins have no current adoption authority.

## Decision and scope deltas

TD-001 is recorded as ACCEPTED for the normal WDDM/API abstraction without app integration. That historical status remains intact. TD-002 requires proof of a concrete frontend. TD-024 retains isolated stock-client research. GPU-010 keeps the v1 baseline independent of a fake remote PCI binding. A different v1 dependency would require explicit review against these constraints. ERG-001/009 and AKT-009 leave the actual driver choice and manufacturer cooperation open.

AKT-001/003 widen the former two-vendor wording in the success definition, host and diagram. GATE-025 keeps both named vendors. AKT-004 and GL-001 retain negotiated behavior and conditional OpenGL in the protocol, client and test matrix. AKT-010 scopes support to measured offers. The phase tests and proof links in the matrix are additions to the audit only. DOK-003 proposals cover the four empty historical phase lists. DOK-004 routes VISION-007 to remote execution and presentation, VISION-008 to real remote residency. No gate has been passed by adding a link.

The historical PHASE-001 prerequisite and GATE-000 hardware mismatch (DOK-015) is still open. Current PHASE-000 and PROJECT_STATE explicitly withhold PHASE-001. The [single proposed experiment](next-functional-slice.md) requires its own authority before runtime work. See the dated read-only device inventory there.
