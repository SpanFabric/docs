# Current product clarifications — 2026-12-12

Generated from the additive current_clarifications namespace in the existing requirement register. Original IDs and all fields remain unchanged. Current source: PDF v0.4 (123 pages), SHA-256 440ccd64fc6bd68a911fba3b93f719050c8b6c92123d497771544b0fefad0bc5. Source instructions grant no execution authority. No Owner acceptance.

## AKT-001 — DIRECT_USER_REQUIREMENT_WITH_DERIVED_PRECISION

AKT-001 - Hersteller- und Cloud-Unabhängigkeit
Herkunft: Direkte aktuelle Nutzeranforderung; technische Präzisierung als Ableitung. Das Ziel
ist die freie Wahl physischer oder virtueller GPUs unabhängig von Hersteller und Anbieter.
NVIDIA, AMD, Intel und weitere Hersteller bilden eine offene Zielmenge. Keine historische
Herstellerliste wird zur dauerhaften Beschränkung erklärt.
Benachbarte Original-IDs: GPU-001, GPU-002, MULTIGPU-008, VISION-010. Quellen: Q28,
Q03.
Abnahmevorschlag für die aktuelle Klarstellung: Die aktuelle Spezifikation und die
Architektur begründen Beschränkungen mit konkreten Fähigkeiten oder Zugangsgrenzen. Als
Breitenbeleg mehrere Hersteller sowie selbst betriebene und Cloud-Ziele einplanen; Auswahl
und Reihenfolge am tatsächlichen Meilenstein festlegen. Einzelne erfolgreiche Kombinationen
nicht zu universellem Support erklären.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-002 — TECHNICAL_DERIVATION

AKT-002 - Neue Geräte und Anbieter über vorgesehene Schnittstellen
Herkunft: Technische Ableitung der aktuellen Nutzeranforderung. Neue Integrationen sollen
ohne Änderung der nutzenden Anwendungen und ohne Austausch des Grundsystems
hinzukommen. Ein gemeinsames API-Backend kann mehrere Hersteller bedienen; optionale
Vendor-Erweiterungen bleiben möglich.
Benachbarte Original-IDs: VISION-001, GPU-006, GPU-007, PROTO-001, PROTO-012,
OPS-012. Quellen: Q28, Q03.
Abnahmevorschlag für die aktuelle Klarstellung: Für eine zusätzliche Integration die
Änderungen und verwendeten Erweiterungspunkte offenlegen. Dieselbe unveränderte
Anwendung verwendet den dokumentierten SpanGPU-Zugang. Backend-/Plugin-Updates sind
zulässig; eine heimliche Bindung des gemeinsamen Protokolls an einen einzelnen Hersteller wird
sichtbar geprüft.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-003 — TECHNICAL_DERIVATION

AKT-003 - Cloud- und Virtualisierungszugang funktional prüfen
Herkunft: Technische Ableitung; Cloud-Beispiele durch Primärquellen eingeordnet. GPU-PC,
Server, VM oder geteilte GPU sind Kandidaten, wenn Hostdienst oder gleichwertige Integration
die nötigen GPU-APIs und Netzwerkzugriff erhalten. Root, Bare Metal und PCIe-Hoheit sind
keine pauschalen Voraussetzungen des semantischen Pfads.
Benachbarte Original-IDs: OPS-002, OPS-008, OPS-012, GPU-004. Quellen: Q28, Q03, Q31,
Q32.
Abnahmevorschlag für die aktuelle Klarstellung: An einem konkreten Angebot
Dienst-/Integrationsausführung, GPU-API, Treiber/Profil, Rechte, Netz und zulässige Nutzung
dokumentieren. Eine blockierte API oder ein Compute-Profil ohne benötigten Grafikpfad erzeugt
eine genaue Einschränkung. Ein geschlossener Streaming-/Inferenzzugang wird nicht allein
wegen seines GPU-Namens als geeignet gezählt.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-004 — TECHNICAL_DERIVATION

AKT-004 - Wahrheitsgemäße Fähigkeiten pro Session
Herkunft: Technische Ableitung auf Grundlage bestehender Fähigkeitsverträge. Nutzbare
Funktionen ergeben sich aus dem belegten Gesamtpfad. Erlaubte, benötigte und ausgehandelte
Fähigkeiten bleiben getrennt. API-Version, Feature-Level und Leistung sind eigene Größen;
unterschiedliche Ziele dürfen unterschiedliche optionale Funktionen anbieten.
Benachbarte Original-IDs: GPU-004, GPU-006, PROTO-007, PROTO-008, PROTO-013.
Quellen: Q28, Q03, Q33.
Abnahmevorschlag für die aktuelle Klarstellung: Angebotene Fähigkeiten gegen echte
Ausführung abgleichen. Fehlende Pflichtfunktionen, unbekannte Pflichtsemantik sowie
unbekannte optionale Erweiterungen gezielt prüfen und entsprechend dem Vertrag behandeln.
Nach Zielwechsel Fähigkeiten neu bestimmen; keinen Erfolg aus einer bloßen
Gerätebezeichnung ableiten.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-005 — EXISTING_CORE_REAFFIRMED

AKT-005 - Lokale Anwendung und zusätzliche GPU erhalten
Herkunft: Bestehender Produktkern im aktuellen Mehrherstellerziel bekräftigt. Anwendung,
Betriebssystem, CPU, RAM, Dateien und normale Anwendungsnetzkommunikation bleiben
lokal. Die vorhandene lokale GPU bleibt über ihren Treiber nutzbar. SpanGPU ergänzt die
Rechnerfunktionen.
Benachbarte Original-IDs: VISION-001, MULTIGPU-001, MULTIGPU-002. Quellen: Q28,
Q03.
Abnahmevorschlag für die aktuelle Klarstellung: Für einen realen Workload lokale
Prozessausführung, tatsächlich entfernte GPU-Ausführung und lokale Ausgabe getrennt belegen.
Die lokale GPU weiterhin auswählen und nutzen können. Eine vollständig in die Cloud
verlagerte Anwendung erfüllt dieses Kriterium nicht.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-006 — TECHNICAL_DERIVATION

AKT-006 - Renderfunktion statt bloßer Adapteranzeige
Herkunft: Abgeleitete Nachweispräzisierung des historischen Produktziels. Ein sichtbarer
Adapter oder virtueller Monitor genügt nicht. Der zugesagte API-Pfad muss echte entfernte
Hardwareausführung einschließlich zugehöriger Ressourcen und korrekter Windows-Ausgabe
nachweisen.
Benachbarte Original-IDs: GPU-003, COMPAT-001, COMPAT-002, VISION-007,
VISION-008. Quellen: Q28, Q03, Q30.
Abnahmevorschlag für die aktuelle Klarstellung: Für den gewählten Workload GPU, Treiber,
Client/Host-Version, API und Netzprofil nennen. Ausführung auf der Remote-GPU mit dafür
geeigneter Evidenz nachweisen; CPU-Renderer oder lokales Ersatzrendern erkennbar
ausschließen beziehungsweise als separaten Diagnosemodus ausweisen.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-007 — TECHNICAL_DERIVATION

AKT-007 - Hersteller- und Anbieterwechsel an Sessiongrenzen
Herkunft: Technische Ableitung unter Erhalt der historischen Fallbackgrenzen. Ein späteres
Ziel darf einen anderen Hersteller oder Standort haben. Die konkrete Session-/Device-Grenze
und gegebenenfalls nötige App-Neustarts werden benannt. Live-Migration, transparente VRAM-
Addition oder Wiederverwendung alter Ressourcen werden nicht vorausgesetzt.
Benachbarte Original-IDs: MULTIGPU-003, MULTIGPU-004, MULTIGPU-005,
MULTIGPU-006, MULTIGPU-008. Quellen: Q28, Q03.
Abnahmevorschlag für die aktuelle Klarstellung: Wechsel zwischen zwei konkret
ausgewählten Zielkonfigurationen an der angegebenen Grenze erproben. Alte Ressourcen und
Berechtigungen kontrolliert abbauen; neues Ziel authentisieren, Fähigkeiten neu aushandeln und
die Anwendung bei Bedarf neu starten. Der erforderliche Neustart ist Teil des Ergebnisses, kein
verschwiegener Erfolg.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-008 — TECHNICAL_DERIVATION

AKT-008 - Grafik, Compute und Herstellerfunktionen getrennt belegen
Herkunft: Abgeleitete Kompatibilitätsgrenze; spätere Ziele bleiben erhalten. Grafik-APIs,
Raytracing, Compute/KI und APIs wie CUDA haben eigene Voraussetzungen und Nachweise.
Gemeinsame Grafikunterstützung erzeugt keine automatische universelle CUDA-Kompatibilität.
Spätere Compute-Module bleiben architektonisch möglich.
Benachbarte Original-IDs: GPU-007, GPU-008, GPU-009. Quellen: Q28, Q03, Q34.
Abnahmevorschlag für die aktuelle Klarstellung: Die Supportmatrix weist die einzelnen
API-/Funktionspfade aus. D3D-/Vulkan-Tests zählen nicht als CUDA-Beleg. Falls ein Compute-
oder Übersetzungsmodul umgesetzt wird, dessen Geräte-, Bibliotheks- und Treibervertrag mit
einem passenden Workload prüfen; DOK-010 bleibt bis zur konkreten Scopeentscheidung offen.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-009 — ARCHITECTURE_RECOMMENDATION_NOT_SELECTED

AKT-009 - Eigener SpanGPU-Adapter als Architekturvorschlag
Herkunft: Empfehlung des Assistenten; keine ausdrückliche Architekturwahl der Nutzerin.
Empfohlen wird ein einheitlicher lokaler SpanGPU-Adapter mit austauschbaren Host-Backends
und passendem Herstellerstack am Remote-Host. Stock-Clienttreiber und die
Herstellerkooperationsoption bleiben dokumentierte Alternativen. WDDM ist kein Gegenbegriff
zum Hersteller-Treiber.
Benachbarte Original-IDs: GPU-010, VISION-001, GPU-006. Quellen: Q28, Q29, Q03, Q05,
Q15, ERG-001, ERG-009.
Abnahmevorschlag für die aktuelle Klarstellung: Vor der technischen Auswahl Gerätehoheit,
lokale API-/Treiberidentität, Remoting-Grenze und Mehrhersteller-/Cloud-Pfad vergleichen.
Eine heutige Entscheidung datiert dokumentieren; die historische fehlende Nutzerentscheidung
nicht rückwirkend erfinden. Der Funktionsnachweis bleibt separat erforderlich.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

## AKT-010 — TECHNICAL_DERIVATION

AKT-010 - Kompatibilität an konkrete Konfigurationen binden
Herkunft: Abgeleitete Evidenzkonkretisierung bestehender Kompatibilitätsanforderungen.
Produktziel, planbarer Support und tatsächlich geprüfte Kombinationen sind getrennt. Die Matrix
benennt GPU/Profil, Treiber, Host/Client, API, Workload und Evidenz. Beispiele im Text sind
keine geprüften Kombinationen.
Benachbarte Original-IDs: COMPAT-001, COMPAT-002, COMPAT-006, COMPAT-007,
COMPAT-008, COMPAT-009, COMPAT-010, COMPAT-011, COMPAT-012. Quellen: Q28,
Q03.
Abnahmevorschlag für die aktuelle Klarstellung: Mindestens die Ergebnisarten getestet,
eingeschränkt, nicht getestet, technisch nicht unterstützt und extern blockiert unterscheiden.
Versionen, Randbedingungen und Einschränkungen festhalten. Kein Ergebnis auf ungeprüfte
Modelle, Cloud-Profile oder Anbieter übertragen; neue Treiber-/Backendstände risikobezogen
prüfen.

Current fulfilment: NOT_VERIFIED; acceptance: NOT_GRANTED.

# Documentary observations

ERG/DA/DOK are source observations, not accepted feature obligations or reproduced runtime findings. The register preserves the historical wording. See the architecture review for the current disposition. DOK entries refer to section 6 of the PDF.

| ID | Source observation | Original neighbors | Disposition |
| --- | --- | --- | --- |
| ERG-001 | Native RTX mit Stock-Clienttreiber gegenüber eigenem WDDM-Adapter | GPU-007, GPU-010 | Open documentary question |
| ERG-002 | Prefetching vor dem tatsächlichen Ressourcenbedarf | CACHE-001, CACHE-002, CACHE-005, CACHE-010, VRAM-001 | Open documentary question |
| ERG-003 | Kompression als WAN-Optimierung mit messbarem Nutzen | CACHE-009, PERF-002, PERF-007 | Open documentary question |
| ERG-004 | Display-, Fenster- und Presentvarianten | COMPAT-001, COMPAT-010, COMPAT-012, TEST-009, WDDM-011 | Open documentary question |
| ERG-005 | 32- und 64-Bit-Anwendungen | COMPAT-001, COMPAT-003, COMPAT-006, COMPAT-013 | Open documentary question |
| ERG-006 | Client ohne lokale diskrete GPU und Headless-Abgrenzung | COMPAT-010, MULTIGPU-001, WIN-002, WIN-004 | Open documentary question |
| ERG-007 | Bildqualität neben Encode-/Decode-Latenz | PERF-011, PERF-013, WDDM-011 | Open documentary question |
| ERG-008 | Authentifizierter, aber bösartiger Host | SEC-002, SEC-005, SEC-007, SEC-010 | Open documentary question |
| ERG-009 | Herstellerkooperierter Remote-WDDM-Clienttreiber | GPU-007, GPU-010 | Open documentary question |
| DA-001 | Anwendungs-Networking bleibt ebenfalls lokal | VISION-002, VISION-003, VISION-004, VISION-005, VISION-006 | Open documentary question |
| DA-002 | Automatischen Rollback als bedingten Hardware-Runner-Entwurf erhalten | LAB-002, OPS-005, RECOVERY-011, WIN-007 | Open documentary question |
| DA-003 | Zentraler automatisierter Project Steward statt nur allgemeiner Governance | CI-012, DOC-014, DOC-018, SOURCE-001, SOURCE-002 | Open documentary question |
| DA-004 | VRAM-Eviction mit erhaltenem Host-Backing und Restore ohne erneuten Client-Upload | CACHE-001, MEM-006, VRAM-001, VRAM-008, VRAM-011 | Open documentary question |
| DA-005 | Hostprozess-Neustart rekonstruiert immutable Ressourcen aus Cache ohne vollständigen Re-Upload | CACHE-002, CACHE-003, HOST-006, RECOVERY-008, VRAM-010 | Open documentary question |
| DA-006 | Remote-VRAM-Persistenz über tausende Frames | CACHE-002, PERF-004, VRAM-001, VRAM-009 | Open documentary question |
| DA-007 | Input→Present als eigene Latenzmetrik | OPS-010, PERF-001, PERF-013 | Open documentary question |
| DA-008 | Remote-VRAM-Hitrate von Ressourcen-Cache-Hitrate unterscheiden | CACHE-010, PERF-004, VRAM-009, VRAM-011 | Open documentary question |
| DA-009 | Mandatory WAN-RTTs pro kritischem Framepfad zählen | PERF-003, SYNC-004, WAN-007, WAN-008, WAN-009 | Open documentary question |
| DA-010 | 20-ms-Pipeline-Nachweis: keine wiederkehrende GPU-Leerlaufphase allein wegen ACK-Warten | PERF-005, PERF-008, SYNC-003, WAN-008 | Open documentary question |
| DA-011 | Mehrstündiges Rendering gemeinsam mit Netzwerkfehlern prüfen | TEST-011, TEST-012, TEST-014, WAN-012, WDDM-007 | Open documentary question |
| DA-012 | Nur rein lokal bekannte Zustandsabfragen ohne WAN beantworten | GFX-003, MEM-001, SYNC-004, SYNC-011, WAN-009 | Open documentary question |
| DA-013 | Pipelinecache-Key enthält Shader, Fixed-Function-State, API-Version und GPU-/Driver-Fingerprint | CACHE-003, CACHE-006, CACHE-007, CACHE-011, GFX-006 | Open documentary question |
| DA-014 | Frames-in-flight dynamisch zwischen Latenz und Durchsatz steuern | PERF-001, PERF-005, WAN-008 | Open documentary question |
| DA-015 | Historische Codec-Präferenz AV1 → HEVC → H.264 mit Decode-Capabilities | GFX-003, GFX-008, PERF-013 | Open documentary question |
| DA-016 | Historische LAN-/Metro-/WAN-Profile mit Bandbreiten und FPS-Zielen | PERF-012, WAN-001, WAN-004, WAN-010 | Open documentary question |
| DA-017 | Derselbe Spieltitel mit wechselbarer DX11-/DX12-/Vulkan-Betriebsart | COMPAT-006, COMPAT-012, DX-006, TEST-010, VK-007 | Open documentary question |
| DA-018 | Level-Load als eigener Ressourcen-/WAN-Stressfall | MEM-006, PERF-002, PERF-014, TEST-014, VRAM-009 | Open documentary question |
| DA-019 | Native Forschungssequenz: zunächst einfaches PCI-Gerät, dann NVMe, dann GPU | No direct ID (native research) | Open documentary question |
| DA-020 | Native Proof-Quantifikator: nvidia-smi hundertfach reproduzierbar | No direct ID (native research) | Open documentary question |
| DA-021 | Native Proof-Quantifikator: 30 Minuten sustained DMA | No direct ID (native research) | Open documentary question |
| DA-022 | D3D12-Research nannte ein nichttriviales Spiel oder Engine-Demo als stärkeren Nachweis | COMPAT-013, DX-006, TEST-007, TEST-010 | Open documentary question |
| DA-023 | Früher Anti-Cheat-Gate erwartete Annahme durch mindestens einen Anbieter, späterer Kit-Gate erlaubt dokumentierte Ablehnung | ANTICHEAT-002, ANTICHEAT-003, ANTICHEAT-005, TRUST-010 | Open documentary question |
| DA-024 | Reconnect-Zeit ist bereits ein konkreter Originalmesswert | OBS-007, PERF-001, RECOVERY-009, RECOVERY-010 | Open documentary question |
| DOK-001 | Alle 396 Requirements haben leere dependencies-Listen. | See source table | Open documentary question |
| DOK-002 | Alle 396 Acceptance-Listen beginnen mit einer Wiederholung der Anforderung; 363 nutzen zusätzlich dieselbe allgemeine Negativfallformel. | See source table | Open documentary question |
| DOK-003 | PHASE-003, 010, 019 und 039 haben requirements: []. | See source table | Open documentary question |
| DOK-004 | VISION-007/008 verweisen allein auf PHASE-000/GATE-000, obwohl dort keine GPU-Implementierung vorgesehen ist. | See source table | Open documentary question |
| DOK-005 | ANTICHEAT-001 ist SHOULD/v1.x, während INV-018 Umgehung strikt ausschließt; ähnliche Spannungen bei WAN-RTT und proprietären Kernabhängigkeiten. | See source table | Open documentary question |
| DOK-006 | Alle 31 Produkt-/Proof-Gates enthalten dieselbe allgemeine pass_rule. | See source table | Open documentary question |
| DOK-007 | Q05/RS02 lässt die erste API offen; Q15 setzt ein D3D12-Gate, das spätere Kit D3D11 zuerst. | See source table | Open documentary question |
| DOK-008 | Früher Native-RTX-Bericht verlangt Stock-NVIDIA am Client; späterer Integrationsbericht benennt den Verzicht ausdrücklich. | See source table | Open documentary question |
| DOK-009 | Performanceprofile sind vorhanden, aber kein bestätigtes universelles SLA. | See source table | Open documentary question |
| DOK-010 | CUDA-Endumfang, Client-Mindesthardware, kommerzielles Modell und verbindliche Endlizenz sind nicht abschließend belegt. | See source table | Open documentary question |
| DOK-011 | Der generische Archivname SpanGPU-BuilderKit.zip enthält v1.2.2; seine generische SHA-Datei passt nicht zu diesen Bytes. | See source table | Open documentary question |
| DOK-012 | Aktueller lokaler Builder-Bericht und Linear-Audit betrachten unterschiedliche Subjects; vollständige Originalchatabdeckung fehlt. | See source table | Open documentary question |
| DOK-013 | Der Erhalt aller 396 Kit-IDs beweist keine vollständige Überführung sämtlicher Prompt-/Researchdetails. | See source table | Open documentary question |
| DOK-014 | Ein früher Bericht nennt Kit v1.1.0; dessen ursprüngliches Archiv ist nicht gesichert. | See source table | Open documentary question |
| DOK-015 | PHASE-001 verlangt GATE-000 als Voraussetzung und Ergebnis; Phase sagt Hardware false, Gate Required. | See source table | Open documentary question |
| DOK-016 | Der neue v0.2-Abnahmevorschlag war bei unbekannten Protokollfeatures zu streng; OpenGL where feasible war verdichtet. | See source table | Open documentary question |
| DOK-017 | Vorhandene Betriebs-, Labor-, Cache-, Release-und Synchronisationsregeln waren in der Lesefassung teilweise nicht erkennbar. | See source table | Open documentary question |
| DOK-018 | Frühe Research-Gates nannten stärkere D3D12-/Anti-Cheat-Nachweise als manche spätere Gatebeschreibung. | See source table | Open documentary question |
| DOK-019 | Q01 nennt unter may require auch automatischen Rollback nach fehlgeschlagenem Treiberdeploy; das Kit erhält Recovery und automatische/manuelle Wege. | See source table | Open documentary question |
