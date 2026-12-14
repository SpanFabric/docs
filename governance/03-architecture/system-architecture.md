# System Architecture

## Decision status — 2026-12-12

The historical hybrid design below is a provisional recommendation, not an implemented
system or an explicit Owner architecture choice. PDF v0.4 section3a/AKT-009,
ERG-001/009, TD-002 and TD-024 preserve that distinction. See the existing
[current requirement supplement](../02-requirements/current-clarifications.md) and
[code/evidence reconciliation](../13-reports/architecture-review.md).

| Option | Device ownership and local identity | Remoting boundary | Trade-off and proof owed |
| --- | --- | --- | --- |
| Stock client vendor driver | Local matching vendor UMD/KMD sees the exported device; host cannot concurrently own that same device incompatibly | Below the stock stack: virtual hardware/device, DMA/GPUVA/MMIO/interrupt/reset semantics | Preserves a stock-client promise for supported devices, but requires vendor/device-specific virtualization and remote latency/reset proof; access/license feasibility is unproven |
| Own SpanGPU adapter (recommendation only) | Local SpanGPU UMD/KMD owns its virtual adapter; host vendor stack owns physical/virtual/shared GPU access | Versioned semantic resource/command/completion protocol through a user-mode service | Replaceable host backends and broad provider access; substantial Windows driver/API/presentation work and compatibility proof remain |
| Manufacturer-cooperated remoting | Ownership and local vendor driver identity depend on an explicit vendor contract | Vendor-supported remoting API/driver boundary, to be established | May preserve vendor capabilities; availability, redistribution, licensing and long-term dependency are not established; ERG-009 remains research |

WDDM contains vendor-provided user/kernel components; it is not the opposite of a
manufacturer driver. Do not equate any of these options with device enumeration or
assume that vendor cooperation exists. Recommendation: evaluate the semantic adapter
against a bounded host hardware proof, then request an explicit dated frontend decision.
No option is selected by this slice.

## Recommended candidate path (not current code)

```text
LOCAL WINDOWS
Unmodified application -> API runtime -> proposed SpanGPU UMD/ICD + WDDM KMD
 -> versioned local ABI -> user-mode client service -> authenticated semantic WAN
REMOTE HOST
 -> session/decoder -> scheduler/resources -> renderer -> host vendor stack -> GPU
 -> completed frame return -> legitimate Windows local presentation
```

Application CPU/RAM/files/input/networking and local GPU remain local. The host owns
remote VRAM residency, resource generations and actual GPU completion. Local shadow
metadata/fence snapshots are not remote authority. Persistent content cache is not
resource-lifetime authority. GPUVA is not a WAN pointer; handles require session/epoch,
bounds, rights and generation validation before access. VRAM budget/eviction and
restore may not silently fabricate allocation success or completion.

Control/auth/capability negotiation, command/resource/readback/frame streams, queue
ordering, cancellation/backpressure and drain are separate contracts. Authenticate
both peers, isolate sessions, bound all untrusted sizes/IDs, and validate host responses
as well as client commands. The concurrency/transaction unit is session+epoch+
resource generation and queue timeline, not a reusable integer handle.

Remote completion must precede observed fence completion and dependent readback.
Timeout, host loss, stale epochs and TDR must produce explicit failure/device loss,
stop admission, revoke old handles, drain or cancel ownership and release resources.
Reconnect creates a new authenticated epoch and renegotiates capabilities. It is not
a promise to restore live applications or mutable VRAM. Windows TDR responsibility
and local GPU containment still need real driver evidence. Session-boundary vendor
switching does not imply live migration or VRAM addition.

Advertised capabilities are the verified intersection/composition of device, access
profile, driver, runtime backend, protocol, frontend and presentation. Distinguish
allowed, required, observed/negotiated, API version, feature level and performance.
PROTO-007/008/013 and conditional OpenGL remain unchanged. Preserve optional
compute/AI/raytracing tracks; no graphics test is a CUDA test.

Cloud suitability requires usable GPU APIs and a runnable host service or equivalent
integration with rights and connectivity. Root/bare metal is not a blanket prerequisite.
A compute-only profile or closed streaming endpoint can be unsuitable for this graphics
path even when marketed with the same GPU model. No support claim without a bound
configuration/workload/result. Existing invariants and all43 phase records are retained.
