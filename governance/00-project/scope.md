# Scope

## Current clarification — 2026-12-12

Source: product scope PDF v0.4, section 3a, AKT-001–010 and section 11;
current Owner request authorizes this reconciliation, not architecture selection or acceptance.
The existing requirement register's current_clarifications namespace is authoritative
for these additions; the original396 records/all14 fields remain unchanged.
See [current clarifications](../02-requirements/current-clarifications.md) and
[actual path and next proof](../13-reports/architecture-review.md).

Unmodified Windows applications/games, OS, CPU, RAM, files, inputs and normal
application networking stay local. An additional hardware accelerated adapter uses
remote GPU execution and remote-authoritative VRAM, returns correct local output,
and preserves use of the local GPU through its existing driver.

Free choice of GPU manufacturer and cloud provider is a direct user requirement.
NVIDIA, AMD, Intel and other manufacturers are a non-exhaustive target set.
Physical, virtual and shared offerings qualify by actual GPU API, driver/profile,
service or equivalent integration, permissions, communication and usage rights.
No blanket root, bare-metal or PCIe ownership requirement applies to a semantic path.
A first concrete configuration is a partial proof, never universal support.

## Existing candidate scope, pending frontend choice

Versioned resource/command/fence protocol; authenticated WAN transport; host backend;
remote-authoritative resources/cache; local presentation; isolation/cleanup;
device-loss/TDR/recovery; signing; compatibility evidence and controlled forks.
The own SpanGPU WDDM adapter with replaceable host backends is a recommendation.
Stock-client device export and manufacturer cooperation remain alternatives. WDDM
and vendor drivers are compatible categories. The local driver identity, device owner
and network boundary must be specified before dependent frontend implementation.

Capabilities apply to the entire selected path. Keep allowed, required and
observed/negotiated values separate (PROTO-013). Unknown optional semantics may be
ignored or rejected according to negotiation (PROTO-007); reject unknown mandatory
semantics (PROTO-008). Preserve conditional OpenGL support where technically feasible,
DX9–12/Vulkan goals and later compute, AI and raytracing. Graphics does not prove CUDA.
GPU/provider switching is at an explicitly defined session/device boundary, possibly
with application restart; no live migration, VRAM addition or old-resource reuse is promised.
No universal performance/SLA or external anti-cheat acceptance is established.

## Provisional first-proof narrowing

Windows 11/D3D11 and a Linux host are historical candidate sequencing, not a
retrospective user architecture decision. One GPU/session, session-local cache
compatible with future persistence, and development test signing can bound a proof.
They cannot narrow the long-term vendor/provider goal or weaken invariants.
No product phase or functionality is accepted by this document update.
