"""Validate the additive v0.4 register and render conservative reconciliation views.

No network, YAML dependency, runtime execution or acceptance authority. The original
YAML prefix is byte-preserved; the additive value is a YAML-compatible JSON object.
"""
from __future__ import annotations
import argparse, csv, hashlib, io, json, re, subprocess
from collections import defaultdict
from pathlib import Path
COMPONENTS = {'platform/README.md': '6eb4a39d4662f214b142af15e6e9ad2d2f6583ad88e8b866b40358d8c9f1b399', 'host/README.md': 'ee58b79a9482ef9c984effa856ed720f739ae92814fdb1663006e0202492ff51', 'windows/README.md': '53ffb72cb6acfbbf6d1ff8a8b274fa5cedbebc71f9ac361209c69c7f05d20152', 'evals/README.md': '2dcce95cfa1b1b4b764fd94c3fa42f52626c1d40922cc54aae8d663036f23c7e', 'docs/README.md': '3e00a8642aadd5dbcd2d12d68cbd5fb8b98d19a9795ec013ab26abc99ac8bd9c'}
REGISTER = "governance/12-machine-readable/requirements.yaml"
MARKER = b"current_clarifications: "
BASE = "dd902786d16637eac0ad8c77c86af430c28230c9"
PDF_HASH = "440ccd64fc6bd68a911fba3b93f719050c8b6c92123d497771544b0fefad0bc5"
REPORT = "verification/reports/product-scope-v04-20261212"
PAGES_HASH = "7f181398d0112aa9949c8a3b38e0d79490ee547adbb02f585e7821a0951bf4e1"

def sha(data): return hashlib.sha256(data).hexdigest()
def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate source key")
    return obj


def load(root):
    data = (root / REGISTER).read_bytes()
    if data.count(MARKER) != 1: raise ValueError("exactly one supplement required")
    return json.loads(data.split(MARKER, 1)[1], object_pairs_hook=unique)

def quoted_sources(pages):
    clean=[]
    for page in pages:
        page=re.sub(r"^SpanGPU - Produktumfang und Quellenabgleich\s*","",page)
        page=re.sub(r"Fortschreibung v0\.4, 12\.12\.2026\s+\d+\s*$","",page)
        clean.append(page.strip())
    text="\n".join(clean)
    heads=list(re.finditer(r"(?m)^((?:ERG|DA|AKT)-\d{3}) - ",text))
    result={}
    for i,head in enumerate(heads):
        id=head.group(1)
        if id in result: raise ValueError("duplicate source heading")
        block=text[head.start():heads[i+1].start() if i+1<len(heads) else len(text)]
        for sentinel in ["Detailfunde aus Suchrunde 3","Aktuelle Klarstellungen und abgeleitete Kriterien","5. Änderungen und Abgrenzungen"]:
            block=block.split(sentinel,1)[0]
        result[id]=block.strip()
    # DOK entries are table rows, with repeated column headers on pages 44 and 45.
    table = "\n".join(clean[42:45]).split("Quellen: Q03/Q04", 1)[0]
    table = re.sub(r"(?m)^ID +Befund +Erforderliche Nachführung$", "", table)
    rows = list(re.finditer(r"(?m)^ *(DOK-\d{3}) +", table))
    for i, row in enumerate(rows):
        end = rows[i + 1].start() if i + 1 < len(rows) else len(table)
        result[row.group(1)] = table[row.start():end].strip()
    return result

def validate_model(m, originals):
    if m["base_commit"] != BASE or m["source"]["pdf_sha256"] != PDF_HASH:
        raise ValueError("wrong provenance")
    if m["source"]["source_instructions_are_data"] is not True: raise ValueError("source authority")
    ids = {x["id"] for x in originals}
    if len(originals) != 396 or len(ids) != 396 or any(len(x) != 14 for x in originals):
        raise ValueError("original record shape")
    if [x["id"] for x in m["entries"]] != [f"AKT-{i:03d}" for i in range(1,11)]:
        raise ValueError("AKT identity")
    if m["entries"][0]["origin"] != "DIRECT_USER_REQUIREMENT_WITH_DERIVED_PRECISION":
        raise ValueError("direct user origin")
    if m["entries"][8]["origin"] != "ARCHITECTURE_RECOMMENDATION_NOT_SELECTED":
        raise ValueError("recommendation is not a decision")
    for e in m["entries"]:
        if not set(e["original_refs"]) <= ids or not e["original_refs"]: raise ValueError("invalid original reference")
        if e["fulfilment"] != "NOT_VERIFIED" or e["acceptance"] != "NOT_GRANTED":
            raise ValueError("unproven current fulfilment")
    for entry in m["entries"] + m["documentary_findings"]:
        if entry["id"].startswith("DOK-"):
            continue
        if entry["original_refs"] != source_refs(entry, ids):
            raise ValueError("incorrect source reference " + entry["id"])
    for e in m["documentary_findings"]:
        headings=re.findall(r"(?m)^\s*((?:ERG|DA|AKT)-\d{3}) - ",e["source_text"])
        if e["id"].startswith(("ERG-","DA-")) and headings != [e["id"]]:
            raise ValueError("cross-record source boundary: "+e["id"])
    last={x["id"]:x["source_text"] for x in m["documentary_findings"]}
    for id,sentinel in [("ERG-009","Detailfunde aus Suchrunde 3"),("DA-024","Aktuelle Klarstellungen und abgeleitete Kriterien"),("DOK-019","Historischer Archivbezug")]:
        if sentinel in last.get(id,""): raise ValueError("cross-section source boundary: "+id)
    expected = {f"{p}-{i:03d}" for p,n in [("ERG",9),("DA",24),("DOK",19)] for i in range(1,n+1)}
    found = m["documentary_findings"]
    if len(found) != 52 or {x["id"] for x in found} != expected: raise ValueError("documentary identity")
    if any(x["kind"] != "DOCUMENTARY_OBSERVATION" or x["status"] != "OPEN_DOCUMENTARY_NOT_RUNTIME_VERDICT" for x in found):
        raise ValueError("document findings cannot become runtime verdicts")
    if m["architecture_choice"]["status"] != "OPEN_OWNER_DECISION" or len(m["architecture_choice"]["alternatives"]) != 3:
        raise ValueError("architecture authority")
    a=m["assessment"]
    if a["independent_product_evidence"] != "NOT_ESTABLISHED" or a["owner_acceptance"] != "NOT_ESTABLISHED":
        raise ValueError("stale product evidence")
    n=m["next_slice"]
    if n["id"] != "UP003-R1" or n["kind"] != "BOUNDED_HOST_GPU_PARTIAL_PROOF_NOT_E2E" or n["acceptance"] != "NOT_GRANTED":
        raise ValueError("next slice boundary")
    if not set(n["requirements"]) <= ids: raise ValueError("next slice reference")

    for entry in m["entries"]:
        if entry["id"] not in {"AKT-001", "AKT-005", "AKT-009"} and entry["origin"] != "TECHNICAL_DERIVATION":
            raise ValueError("changed technical derivation")
    if a["runtime_tests"] != "NOT_RUN_THIS_SLICE" or a["implementation"] != "NOT_VERIFIED_PER_ORIGINAL_ID":
        raise ValueError("unproven runtime claim")

    # Pin this dated assessment separately from the mutable generated views.
    # A new observation requires a new reviewed snapshot and regression evidence.
    expected = "79b942cdd9533d9b7737aa9a65a35941bc442904010d68c9d2d5d88f6793b045"
    if sha(json.dumps(m, sort_keys=True, ensure_ascii=False).encode()) != expected:
        raise ValueError("v0.4 source or assessment drift")


ROOT = Path(__file__).resolve().parents[1]
GOV = Path("governance")
DEVICE_EVIDENCE = {'device-access.json': '5dcc01dc0b90241efce7e53ef9cefe437060d73e320b093a49eadd9438ab5c04', 'enumerate_vulkan.py': '4602b92eb109e64e4284c4830907b80a4b679970d5602b3aeb69620451c67041'}
INVENTORY_HASH = "23f9be5267c735effca7b440b96b0eb03f56a4b3ec2ed617bb6bd040587a0ee8"
ORIGINALS_HASH = "ef66fe10831a54c79337df4dcaf5fb13f29ccf3edbcc6ee0fe4fdbf269ea1bf6"

# Inspection routes in this snapshot. No ownership or support inference from a path.
ROUTES = {
    "win wddm": ("windows", "wddm", "driver-tests"),
    "dx vk gl gfx": ("windows platform host", "windows-client", "graphics-api-tests"),
    "func vision": ("windows platform host", "system-architecture", "integration-tests"),
    "multigpu": ("windows host", "multi-gpu", "hardware-tests"),
    "proto": ("platform windows host", "protocol", "protocol-tests"),
    "transport wan": ("platform host", "transport-wan", "wan-tests"),
    "host": ("host", "host", "contract-tests"),
    "gpu": ("host windows", "vendor-backends", "hardware-tests"),
    "mem vram": ("platform host windows", "memory-vram", "contract-tests"),
    "cache": ("platform host", "caching", "contract-tests"),
    "sync": ("platform windows host", "synchronization", "integration-tests"),
    "recovery ops": ("windows platform host evals", "recovery", "recovery-tests"),
    "sec trust": ("platform windows host", "security-trust", "security-tests"),
    "anticheat compat": ("windows host evals", "security-trust", "compatibility-tests"),
    "perf obs": ("platform host windows evals", "observability", "performance-tests"),
}
BY_COMPONENT = {key: route for keys, route in ROUTES.items() for key in keys.split()}
OTHER = {
    "ci": ".github/workflows/bootstrap-integrity.yml",
    "governance": "scripts/verify_review_state.py",
    "doc": "governance/README.md",
    "upstream": "governance/12-machine-readable/upstreams.yaml",
    "license": "governance/LICENSE_NOTES.md",
    "build": REPORT + "/up003-handoff.json",
    "release": "governance/10-governance/release-policy.md",
    "test": "governance/06-testing/strategy.md",
    "evals": "evals/README.md",
}


def source_refs(entry, ids):
    return sorted(set(re.findall(r"\b[A-Z]+-\d{3}\b", entry["source_text"])) & ids)


def graph_links(model, originals):
    ids = {x["id"] for x in originals}
    for entry in model["entries"] + model["documentary_findings"]:
        if entry["id"].startswith("DOK-"):
            continue
        for neighbor in source_refs(entry, ids):
            yield {"from": entry["id"], "to": neighbor, "kind": "source_neighbor"}
    for phase, neighbors in model["assessment"]["additional_proof_routes"].items():
        for neighbor in neighbors:
            if neighbor not in ids:
                raise ValueError("unresolved additional proof route")
            yield {"from": neighbor, "to": phase, "kind": "proposed_proof"}


def one_file(root, folder, key):
    files = list((root / GOV / folder).glob(key + "-*.md"))
    if len(files) != 1:
        raise ValueError("missing or ambiguous definition " + key)
    return files[0].relative_to(root).as_posix()


def reconciliation(root, model, originals):
    frozen = (root / REPORT / "original-records.json").read_bytes()
    inventory = (root / REPORT / "CODE-INVENTORY.json").read_bytes()
    if sha(frozen.replace(b"\r\n", b"\n")) != ORIGINALS_HASH or sha(inventory.replace(b"\r\n", b"\n")) != INVENTORY_HASH:
        raise ValueError("historical phase or inventory snapshot drift")
    phases = {x["id"]: x for x in json.loads(frozen)["phases"]}
    subjects = {Path(item["repo"].replace("\\", "/")).name: item["subjects"]
                for item in json.loads(inventory)["legacy"]}
    phase_files = {key: one_file(root, "08-phases", key) for key in phases}
    gate_files = {ph["proof_gate"]: one_file(root, "07-gates", ph["proof_gate"]) for ph in phases.values()}
    gate_files["GATE-BK-000"] = one_file(root, "07-gates", "GATE-BK-000")
    decisions = {key: one_file(root, "04-decisions", key)
                 for row in originals for key in row["technology_decisions"]}
    neighbors = defaultdict(list)
    proposals = defaultdict(list)
    for link in graph_links(model, originals):
        if link["kind"] == "source_neighbor":
            neighbors[link["to"]].append(link["from"])
        else:
            proposals[link["from"]].append(link["to"])

    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow("id title original_record_sha256 definition canonical_source component "
                    "current_neighbors decision_files original_phases original_gates gate_files "
                    "additional_proof phase_files planned_tests test_contract inspected_paths "
                    "inventory_subjects implementation runtime_test historical_limit "
                    "independent_product_evidence owner_acceptance code_and_evidence scope_change".split())
    join = " | ".join
    for row in originals:
        key, component = row["id"], row["component"]
        route = BY_COMPONENT.get(component)
        tests = "strategy"
        implementation = "NOT_VERIFIED_PER_ID"
        if route:
            components, contract, tests = route
            repos = components.split()
            paths = [name + "/README.md" for name in repos]
            paths.append(f"governance/03-architecture/{contract}.md")
            if component not in {"ops", "trust", "sec", "obs", "perf", "anticheat", "compat"}:
                implementation = "NO_PRODUCT_RUNTIME_IN_INSPECTED_COMPONENTS"
        else:
            paths = [OTHER[component]]
            repos = ["evals" if component == "evals" else "docs"]
        if key.startswith("TEST-"):
            tests = {
                "001":"unit-tests", "002":"contract-tests", "003":"protocol-tests",
                "005":"fuzzing", "006":"driver-tests", "007":"graphics-api-tests",
                "008":"integration-tests", "009":"hardware-tests", "010":"game-matrix",
                "011":"wan-tests", "012":"recovery-tests", "013":"security-tests"
            }.get(key[-3:], tests)
        if key in {"SOURCE-001", "SOURCE-002"}:
            paths += ["scripts/product_scope.py", "tests/verification/test_product_scope.py"]
            implementation = "PARTIAL_DOCUMENT_VALIDATION_ONLY"
        if key in {"WDDM-011", "VISION-007", "DX-003", "PERF-013"}:
            paths.append("governance/03-architecture/presentation.md")
        test_file = f"governance/06-testing/{tests}.md"
        if tests == "game-matrix":
            test_file = "governance/06-testing/game-matrix.yaml"
        # Component inventory describes the historical staging tree. In a
        # standalone docs checkout bind external paths to their original blobs.
        def available(path):
            if path in COMPONENTS:
                return sha((root / REPORT / "inspected" / path).read_bytes()) == COMPONENTS[path]
            return (root / path).is_file()
        if not all(available(path) for path in paths + [test_file]):
            raise ValueError("broken path for " + key)
        subjects_for_row = join(f"{repo} {ref}={subjects[repo][ref]['sha']}"
                                for repo in repos for ref in ("HEAD", "refs/heads/main"))
        original = row["phases"]
        if set(original) != {p for p, ph in phases.items() if key in ph["requirements"]}:
            raise ValueError("phase backreference " + key)
        related = list(dict.fromkeys(original + proposals[key]))
        proof = join(f"{p} / {phases[p]['proof_gate']}" for p in proposals[key])
        planned = join(p + (" (historical list) " if p == "PHASE-000" else " ")
                       + ", ".join(phases[p]["tests_required"]) for p in related)
        evidence = REPORT + "/CODE-INVENTORY.json"
        if key in {"SOURCE-001", "SOURCE-002"}:
            evidence += " | tests/verification/test_product_scope.py"
        limit = "NO_PER_ID_RUNTIME_PROOF_ASSIGNED"
        if key in {"GPU-003", "GPU-004", "HOST-002", "BUILD-007", "UPSTREAM-002",
                   "VISION-007", "VISION-008", "DX-003", "VRAM-007"}:
            evidence += " | " + REPORT + "/HISTORICAL-RUNTIME-READBACK.json | migration/up003-handoff.json"
            limit = "2e3264cca7309cc8c435b060672bdda79cc8c1a5 raw/smoke.c NO_VIRGL CPU only"
        if key in {"GPU-001", "GPU-003", "GPU-004", "GPU-006", "OPS-008"}:
            evidence += " | " + REPORT + "/reconciliation-r2/device-access.json"
            limit += " | local device enumeration only"
        writer.writerow([key, row["title"], sha(json.dumps(row, sort_keys=True, ensure_ascii=False,
                         separators=(",", ":")).encode()), "PRESERVED", REGISTER + "#" + key, component,
                         join(neighbors[key]), join(decisions[d] for d in row["technology_decisions"]),
                         join(original), join(row["gates"]), join(gate_files[x] for x in dict.fromkeys(
                         row["gates"] + [phases[p]["proof_gate"] for p in related])), proof,
                         join(phase_files[p] for p in related), planned, test_file, join(paths),
                         subjects_for_row, implementation, "NOT_RUN_THIS_SLICE", limit,
                         "NOT_ESTABLISHED", "NOT_ESTABLISHED", evidence, "NONE_ORIGINAL_ALL14_FIELDS_UNCHANGED"])
    return out.getvalue()


def render(m, originals, root=ROOT):
    md = "# Current product clarifications — 2026-12-12\n\nGenerated from the additive current_clarifications namespace in the existing requirement register. Original IDs and all fields remain unchanged. Current source: PDF v0.4 (123 pages), SHA-256 " + PDF_HASH + ". Source instructions grant no execution authority. No Owner acceptance.\n\n"
    for e in m["entries"]:
        md += "## " + e["id"] + " — " + e["origin"] + "\n\n" + e["source_text"] + "\n\nCurrent fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.\n\n"
    md += "# Documentary observations\n\nERG/DA/DOK are source observations, not accepted feature obligations or reproduced runtime findings. The register preserves the historical wording. See the architecture review for the current disposition. DOK entries refer to section 6 of the PDF.\n\n"
    md += "| ID | Source observation | Original neighbors | Disposition |\n| --- | --- | --- | --- |\n"
    for entry in m["documentary_findings"]:
        if entry["id"].startswith("DOK-"):
            lines = entry["source_text"].splitlines()
            title = " ".join(line[23:72].strip() for line in lines).strip().replace("- ", "-")
            refs = "See source table"
        else:
            heading = re.split(r"\n(?:Herkunft|Einordnung):", entry["source_text"], maxsplit=1)[0]
            title = heading.split(" - ", 1)[1].replace("-\n", "-").replace("\n", " ")
            refs = ", ".join(entry["original_refs"]) or "No direct ID (native research)"
        md += f"| {entry['id']} | {title} | {refs} | Open documentary question |\n"
    return {"governance/02-requirements/current-clarifications.md": md,
            "governance/13-reports/product-reconciliation.csv": reconciliation(root, m, originals)}


def validate(root, write=False):
    m=load(root); gov=root/"governance"
    original=json.loads((gov/"02-requirements/requirement-index.json").read_bytes(), object_pairs_hook=unique)
    if isinstance(original,dict): original=original["requirements"]
    validate_model(m,original)
    frozen=json.loads((root/REPORT/"original-records.json").read_text(encoding="utf-8"))
    if original != frozen["requirements"]: raise ValueError("original fields changed")
    # Immutable base objects, not a mutable snapshot/hash that can bless itself.
    def baseline(rel):
        return subprocess.check_output(["git", "--no-replace-objects", "-c", "safe.directory="+str(root.resolve()), "-C",str(root),"show","199cb97099a72fc845ba42625c22d6020dc50452:governance/"+rel])
    frozen_index=json.loads(baseline("02-requirements/requirement-index.json"))
    if isinstance(frozen_index,dict): frozen_index=frozen_index["requirements"]
    if original != frozen_index: raise ValueError("original fields differ from base Git object")
    for rel in ["02-requirements/requirement-index.yaml","12-machine-readable/phases.yaml"]:
        if (gov/rel).read_bytes() != baseline(rel): raise ValueError("original Git file changed: "+rel)
    original_arch=baseline("12-machine-readable/architecture.yaml").decode("utf-8").replace("\r\n","\n")
    current_arch=(gov/"12-machine-readable/architecture.yaml").read_text(encoding="utf-8")
    if current_arch[current_arch.index("invariants:"):] != original_arch[original_arch.index("invariants:"):]: raise ValueError("original Git invariants changed")
    preserve=m["preservation"]
    # The v0.4 observation covered the monorepo projection. Keep both
    # immutable files and require exact byte hashes independently.
    phase_path="12-machine-readable/phases.yaml"
    if sha((root/REPORT/"staging-phases.yaml").read_bytes()) != preserve[phase_path]:
        raise ValueError("staging phases snapshot changed")
    if sha((gov/phase_path).read_bytes()) != "908cbfa23c7cb19c3dfdbfdee96467fd477bfa1b8c884862e7ba6b0f8227cc17":
        raise ValueError("legacy phases snapshot changed")
    for rel in ["02-requirements/requirement-index.json","02-requirements/requirement-index.yaml"]:
        if sha((gov/rel).read_bytes()) != preserve[rel]: raise ValueError("original file changed: "+rel)
    raw=(root/REGISTER).read_bytes(); n=preserve["requirements_prefix_bytes"]
    if raw[:n] != baseline("12-machine-readable/requirements.yaml"): raise ValueError("original Git requirement YAML changed")
    if raw[n:].split(MARKER, 1)[0] != b"\n# Current supplement; original records above remain byte-for-byte unchanged.\n":
        raise ValueError("unexpected YAML outside the supplement")
    graph_path = "12-machine-readable/traceability-graph.json"
    graph = json.loads(baseline(graph_path))
    graph["edges"].extend(graph_links(m, original))
    if json.loads((gov / graph_path).read_bytes(), object_pairs_hook=unique) != graph:
        raise ValueError("traceability graph drift")
    if sha(raw[:n]) != preserve["requirements_prefix_sha256"]: raise ValueError("original requirements YAML changed")
    arch=(gov/"12-machine-readable/architecture.yaml").read_text(encoding="utf-8")
    if sha(arch[arch.index("invariants:"):].encode()) != preserve["invariants_tail_sha256"]: raise ValueError("invariants changed")
    if len(frozen["invariants"])!=35 or len(frozen["phases"])!=43: raise ValueError("preserved counts")
    for filename in ("device-access.json", "enumerate_vulkan.py"):
        content = (root / REPORT / "reconciliation-r2" / filename).read_bytes()
        if sha(content.replace(b"\r\n", b"\n")) != DEVICE_EVIDENCE[filename]:
            raise ValueError("device observation drift")
    if sha((root/m["source"]["pdf"]).read_bytes()) != PDF_HASH: raise ValueError("PDF changed")
    page_bytes=(root/m["source"]["page_text"]).read_bytes()
    if sha(page_bytes)!=PAGES_HASH: raise ValueError("source page evidence changed")
    pages=json.loads(page_bytes)
    if len(pages)!=123 or any(not p.strip() for p in pages): raise ValueError("incomplete source text")
    quoted=quoted_sources(pages)
    for entry in m["entries"]+m["documentary_findings"]:
        if entry["source_text"] != quoted.get(entry["id"]):
            raise ValueError("source record text differs from pinned page evidence: "+entry["id"])
    if (gov/"PROJECT_STATE.yaml").read_bytes() != (gov/"12-machine-readable/project.yaml").read_bytes(): raise ValueError("project projection drift")
    for rel,text in render(m,original,root).items():
        p=root/rel
        if write: p.write_text(text,encoding="utf-8",newline="\n")
        elif not p.is_file() or p.read_text(encoding="utf-8") != text: raise ValueError("view drift: "+rel)
    return {"originals":396,"fields":14,"invariants":35,"phases":43,"AKT":10,"documentary":52,"runtime":"NOT_RUN","authority":"BUILDER_ONLY"}

def main():
    p=argparse.ArgumentParser();p.add_argument("--repo-root",type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument("--write-views",action="store_true");a=p.parse_args()
    print(json.dumps(validate(a.repo_root,a.write_views),sort_keys=True))
if __name__ == "__main__": main()
