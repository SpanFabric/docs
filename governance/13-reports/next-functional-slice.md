# Local product integration | 2026-12-14

The original v0.4 assessment and its generated views are historical. The
subsequent local software path at docs staging 118a2a83 has a separate host
worker, the platform local client and full RGBA8 returns on llvmpipe.
For the paired checkouts see SpanFabric/platform local/README.md. Recheck
the exact heads and evidence before drawing any readiness conclusion.
The first open local feature is bounded resource upload and byte-exact
roundtrip through the existing core. Preserve the researched Neptune/DXVK
pins and graphics decoder. Draws, unchanged Windows D3D11 apps, local
presentation and Steam remain open. No provider or frontend choice follows.
The hardware track below remains separate. No migration or phase promotion.

## Historical UP003-R1 plan (2026-12-12)

## Goal and admission

Make the existing pinned Neptune renderer execute one real D3D11 GPU resource clear,
observe completion and read back an exact RGBA8 image. No Windows application,
WAN path, local presentation, WDDM TDR, CUDA or product acceptance is proved.
No frontend choice is implicit. This is the single next slice, not several alternative
implementation tracks. The proposed diagnostic uses GPU-003/004/006 for hardware identity and capabilities,
HOST-002 for command dispatch, MEM-002/007 and VRAM-007 for bounded staging and
readback, and SYNC-003/009/011 for actual completion and timeout. MEM-001 and
PROTO-013 constrain future integration. The full requirements remain open.

### Current authority and local observations · 2026-12-12

PHASE-000 is in progress. PROJECT_STATE withholds PHASE-001. GATE-000 is unpassed
and DOK-015 remains unresolved. Check authorization before implementation. This
proposal would require a separately authorized bounded host experiment or the normal
phase approval route. It does not activate PHASE-001, change the existing UP-003
handoff or authorize access to any hosted environment.

Windows enumerated a GeForce GTX 1080 (PCI 10de:1b80, 8192 MiB, driver 560.94,
Vulkan 1.3.280). The loader warned of a registry layer manifest lookup failure.
The default WSL Ubuntu 24.04.5 x86_64 environment exposed /dev/dxg but no render
nodes. The Vulkan loader returned exactly one device, llvmpipe (CPU). Its default
library search did not resolve d3d11, dxgi or virglrenderer. This probe cannot rule
out a library installed elsewhere. No GPU command or cloud service was exercised.

Reproduce this observation from the registered Windows checkout in PowerShell.
The probe creates a Vulkan instance, queries physical devices and destroys the
instance. Device type 4 is a CPU. Successful enumeration has no hardware PASS meaning.

~~~powershell
nvidia-smi.exe --query-gpu=name,driver_version,pci.bus_id,memory.total --format=csv
vulkaninfo.exe --summary
Get-Content -Raw verification/reports/product-scope-v04-20261212/reconciliation-r2/enumerate_vulkan.py | wsl.exe -e python3 -B -
~~~

See device-access.json alongside the probe. For the proposed proof allocate one
recoverable Ubuntu 24.04 x86_64 Linux runner with graphics-capable Vulkan, a
compatible driver and permission to run the backend. A GTX 1080 is a candidate
only if it meets the pinned stack's requirements. Record actual UUID, PCI identity
where exposed, driver/firmware, API and features, host OS, lease and permissions.
An appropriate VM or shared profile can qualify. For acceptance evidence the
runner must be exclusively leased, fingerprinted and checked for contamination
under INV-033. Require out-of-band recovery or equivalent, management access,
off-machine evidence storage and a reset check per the hardware test contract.
The product goal imposes no general root or bare-metal requirement.

Current admission is BLOCKED_ACCESS. No suitable Linux graphics device, authorized
remote host lease or admitted DXVK runtime was established. No rental or deployment.

## Files and prerequisite reconciliation in this one slice

Use the canonical Git store/registered checkout. Inspect the preserved UP-003 docs
subject 2e3264cca7309cc8c435b060672bdda79cc8c1a5 and existing lifecycle contract.
Bring forward only the required reviewed baseline/harness material through a governed
local patch; do not merge/push, copy repositories, alter old evidence or mark UP003
accepted. Before hardware admission, repair source inventory to include both omitted
symlinks (UP003-FB-002) and correct new-attempt lifecycle history (UP003-FB-001), with
regressions on the old failing inputs and independent review. Preserve old findings.

Affected planned files: canonical UP-003 baseline/provenance and its regression test;
host-side proof harness in the existing host component, e.g. host/tests/neptune_gpu_proof.c;
a bounded host/tests/run_neptune_gpu_proof.py runner and tests/verification regression;
report artifacts under verification/reports/up003-r1/<attempt>. Exact placement must
respect local AGENTS and migration/up003-handoff.json (currently NOT_REAPPLIED).
No broad host daemon, custom protocol, new renderer or KMD implementation.

Renderer pin: utmapp/virglrenderer 111a6d89a466f35dad9ed5fd05623aa9edc1db6d,
tree 0359021474f2df92508ac006b9a04dec036031a9. SDK pin osy/dxvk
e3386161a0fd2ae4ea3eaae0f559cf08ee705678 is not a runtime proof. Inspect that fork's
existing build tooling and Neptune ABI/dispatch before implementing command encoding.
Use its actual generated protocol, resource and fence APIs; do not guess numeric opcodes,
flags or declare init success to be completion. Pin/build and license-admit the matching
D3D11/DXGI runtime (including shared-resource extension); if this cannot be admitted
without a larger backend change, report the precise blocker, do not switch renderers.

## Reproducible runner contract to implement

The following are proposed entrypoints to be implemented by the follow-up, not existing
commands or successful runs. Run from the selected canonical checkout on the admitted
Linux host (Windows remains the control plane; invoke WSL only for Linux tooling).

```text
python3 host/tests/run_neptune_gpu_proof.py --preflight --config <reviewed-config.json>
python3 host/tests/run_neptune_gpu_proof.py --case clear-readback --config <reviewed-config.json> --attempt <new-id>
python3 host/tests/run_neptune_gpu_proof.py --case missing-backend --config <reviewed-config.json> --attempt <new-id>
python3 host/tests/run_neptune_gpu_proof.py --case wrong-device --config <reviewed-config.json> --attempt <new-id>
python3 host/tests/run_neptune_gpu_proof.py --case timeout-cleanup --config <reviewed-config.json> --attempt <new-id>
```

Config includes exact GPU identity, renderer/runtime hashes, driver/API, read-only
library paths, limit (64MiB proof resource budget), 10-second completion deadline,
64x64 RGBA8_UNORM target, and durable report destination. Refuse missing/wrong GPU,
CPU/software ICD, missing symbol/backend, reused attempt, changed subject/config or
unexpected device. No silent auto-download/latest versions or fallback.

Inspect src/neptune/npt_library.c, npt_renderer.c, npt_context.c and npt_dispatch.c
in the pinned renderer. Trace device creation, the decoded clear and staging copy
to the named process and device. An init callback, an ACK or a software buffer
alone cannot establish dispatch. Before each clear, initialize the target to a
different sentinel. Record the expected 16,384 tight RGBA bytes, real row pitch,
attempt, queue and completion IDs. Exclude row padding from comparison. Wait for
the staging copy to finish before CPU access. Compare outstanding harness-owned
resources and descriptors against the pre-run baseline after teardown, with zero
outstanding owned objects. Treat driver cache memory separately.

Use the pinned renderer context/decoder path to create the real D3D11 device and target,
clear to an exactly representable color (RGBA bytes 0,255,0,255), submit, wait for real
queue/query/fence completion according to that ABI, copy to staging and read back all
4096 pixels with documented pitch/orientation. Record sequence IDs and actual backend
GPU identity correlated with the selected Vulkan physical device. A separate direct
Vulkan/DXVK clear is diagnostic only and cannot satisfy the renderer-path criterion.
Bind the runtime-loaded D3D11/DXGI libraries by resolved path/hash (NPT_D3D11_LIBRARY_PATH,
NPT_DXGI_LIBRARY_PATH); inspect the actual loader, do not assume SDK or dlopen proves
GPU use. No RT/compute/shared-host trust claim from this isolated single-session test.

Negative controls must return nonzero with a typed result, no PASS or fallback. Test
missing backend and mismatched identity before submission. For timeout use a bounded
process/callback fault injection, not a destructive GPU hang/reset; kill/drain only
owned test children, release resources/FDs, mark the attempt failed and start a fresh
context/attempt. Old completion/resource IDs must not satisfy the new attempt.
Repeat clean success twice and the failure/restart sequence; record GPU resource/FD
baseline versus teardown with a documented measurement tolerance and no stale objects.
This checks harness cleanup, not Windows TDR or production multi-tenant isolation.

## Oracles and bounded acceptance criteria (proposed, not passed)

1. Source-complete reproducible renderer/runtime artifacts, original Git object identities,
   symlink inventory and exact configuration all verified; independent review closes the
   new-attempt regressions for UP003-FB-001/002 without rewriting old history.
2. Commands pass through the pinned Neptune decoder to the admitted hardware device;
   actual completion precedes exact 64x64 pixel equality on both clean runs. CPU/local
   replacement, init-only, enumeration-only or direct-backend bypass cannot pass.
3. All three negative controls fail closed with durable distinct attempt-bound errors;
   restart succeeds only with fresh IDs and verified bounded resource/FD cleanup.
4. Independent Fresh Breaker reproduces success and failure/restart against exact
   commit/tree, artifact/config/GPU identities. Any READY applies to this host proof
   only; no phase/gate/Owner acceptance or remote Windows E2E claim.

Artifacts: source/object inventory, toolchain/build commands and outputs, runtime
loader paths/hashes, GPU API identity, raw command/completion trace, expected/actual
pixel bytes/hash, failure results, cleanup measurements and independent review.
Temporary raw output may be in ordinary temp but durable evidence must be in the
repository/authorized artifacts. Current auth and authority boundaries remain intact.

## Immediately usable follow-up request

Setze ausschließlich UP003-R1 nach diesem Vertrag fort. Prüfe den aktuellen
Git-Stand, den unveränderten Bootstrap und die Befugnis für den begrenzten
Hostversuch. PHASE-001 bleibt gesperrt. Wiederhole die dokumentierte Geräteabfrage.
Prüfe die tatsächliche Linux-Grafik- und Runtime-Verfügbarkeit. Erfasse fehlende
Berechtigungen oder fehlende Hardware ausdrücklich als Blocker. Bewahre die
396 Originaleinträge, 35 Invarianten, 43 Phasen und die historische Evidence.
Behandle UP003-FB-001/002 mit Regressionen in einem neuen Versuch. Implementiere
im autorisierten Umfang den Neptune-D3D11-Test mit Hardwarebindung, Clear,
Completion, exaktem Readback aller 4096 Pixel, drei Negativkontrollen und
Wiederanlauf. Prüfe den exakten Stand nach dem Verification Contract einschließlich
unabhängigem Fresh Breaker. Halte Windows-, WAN- und Present-Nachweise offen.
Keine Architekturwahl, Ersatzintegration, Owner-Acceptance, Treiberentwicklung,
Veröffentlichung, Push, Merge, Hosting oder Umschaltung.
