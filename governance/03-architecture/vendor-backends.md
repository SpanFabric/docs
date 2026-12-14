# Vendor Backends
`RGPU_BACKEND` isolates renderer/vendor specifics from session/resource/transport logic. Initial D3D11 host proof may use Neptune/virglrenderer + DXVK Native/Vulkan. Vulkan may use virglrenderer/Venus/gfxstream-derived paths. NVIDIA/AMD capabilities are negotiated, not hardcoded.

Vendor-specific extensions are optional feature namespaces. The generic protocol must continue working when a backend changes vendor or host OS. Stock vendor **host** drivers are expected external system dependencies; stock vendor Windows **client** drivers are not a v1 requirement.

2026-12-12 · AKT-001–004/008/009. The client-driver rule describes the semantic v1 candidate and preserves GPU-010. Other manufacturers and cloud providers remain eligible. Check profile, driver, GPU API rights, service or equivalent integration, network access and end-to-end feature support. A backend can serve several manufacturers. Keep vendor extensions optional and require new evidence for compute, CUDA, AI and ray tracing. The [other driver strategies](system-architecture.md) remain open.
