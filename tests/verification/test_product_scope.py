"""Source authority, preservation and conservative evidence regression checks."""
import copy,json,unittest
from pathlib import Path
from scripts import product_scope as scope
ROOT=Path(__file__).resolve().parents[2]
class ProductScopeTests(unittest.TestCase):
    def setUp(self):
        self.model=scope.load(ROOT)
        self.originals=json.loads((ROOT/scope.REPORT/"original-records.json").read_text(encoding="utf-8"))["requirements"]
    def test_real_register_and_generated_views(self):
        self.assertEqual(scope.validate(ROOT)["originals"],396)
    def test_reject_invented_acceptance(self):
        self.model["entries"][0]["acceptance"]="ACCEPTED"
        with self.assertRaisesRegex(ValueError,"unproven"):scope.validate_model(self.model,self.originals)
    def test_reject_recommendation_as_owner_decision(self):
        self.model["architecture_choice"]["status"]="SELECTED"
        with self.assertRaisesRegex(ValueError,"authority"):scope.validate_model(self.model,self.originals)
    def test_reject_documentary_finding_as_product_verdict(self):
        self.model["documentary_findings"][0]["status"]="FIXED"
        with self.assertRaisesRegex(ValueError,"runtime verdict"):scope.validate_model(self.model,self.originals)
    def test_reject_unknown_original_reference(self):
        self.model["entries"][0]["original_refs"].append("GPU-999")
        with self.assertRaisesRegex(ValueError,"reference"):scope.validate_model(self.model,self.originals)
    def test_reject_host_smoke_as_e2e(self):
        self.model["next_slice"]["kind"]="E2E"
        with self.assertRaisesRegex(ValueError,"boundary"):scope.validate_model(self.model,self.originals)
    def test_no_definition_claims_as_execution_in_matrix(self):
        views=scope.render(self.model,self.originals)
        import csv,io
        rows=list(csv.DictReader(io.StringIO(views["governance/13-reports/product-reconciliation.csv"])))
        self.assertEqual(len(rows),396)
        self.assertTrue(all(r["runtime_test"]=="NOT_RUN_THIS_SLICE" and r["independent_product_evidence"]=="NOT_ESTABLISHED" for r in rows))
    def test_source_record_boundaries(self):
        scope.validate_model(self.model,self.originals)
    def test_reject_cross_record_source_spill(self):
        self.model["documentary_findings"][0]["source_text"] += "\nDA-001 - next record"
        with self.assertRaisesRegex(ValueError,"source boundary"):
            scope.validate_model(self.model,self.originals)
    def test_reject_valid_but_unrelated_source_id(self):
        self.model["entries"][0]["original_refs"] = ["WIN-001"]
        with self.assertRaises(ValueError):
            scope.validate_model(self.model,self.originals)

    def test_reject_relabelled_derivation_or_false_test(self):
        for key in ["origin", "runtime_tests", "implementation"]:
            with self.subTest(key=key):
                model=copy.deepcopy(self.model)
                target=model["entries"][1] if key=="origin" else model["assessment"]
                target[key]="DIRECT_USER_REQUIREMENT" if key=="origin" else "PASS"
                with self.assertRaises(ValueError):
                    scope.validate_model(model,self.originals)

    def test_path_specific_phase_tests_and_historical_gaps(self):
        import csv,io
        text=scope.render(self.model,self.originals)["governance/13-reports/product-reconciliation.csv"]
        rows={row["id"]:row for row in csv.DictReader(io.StringIO(text))}
        self.assertIn("Protocol negotiation tests",rows["PROTO-007"]["planned_tests"])
        self.assertIn("PHASE-008",rows["PROTO-008"]["original_phases"])
        self.assertIn("DA-001",rows["VISION-002"]["current_neighbors"])
        self.assertIn("ERG-008",rows["SEC-002"]["current_neighbors"])
        self.assertIn("GATE-003",rows["VISION-007"]["additional_proof"])
        self.assertEqual(rows["VISION-007"]["original_gates"],"GATE-000")
        self.assertIn("GATE-007",rows["VISION-008"]["additional_proof"])
        self.assertIn("GATE-019",rows["WDDM-007"]["additional_proof"])
        self.assertIn("windows/README.md",rows["WDDM-005"]["inspected_paths"])
        self.assertIn("host/README.md",rows["GPU-004"]["inspected_paths"])
        self.assertIn("NO_VIRGL",rows["GPU-003"]["historical_limit"])

    def test_scope_retains_open_vendor_set(self):
        self.assertIn("non-exhaustive",(ROOT/"governance/00-project/scope.md").read_text(encoding="utf-8"))
if __name__=="__main__":unittest.main()
