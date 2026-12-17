import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from atelier_linguas.core import chart_svg, demo_project, plan, readiness
from atelier_linguas.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")
KEYS = ['fictional', 'ethics', 'metrics', 'warnings', 'tryTitle', 'demoBtn', 'waiting', 'ok', 'err', 'limits', 'footer', 'title', 'subtitle', 'slogan', 'heroTitle', 'heroText', 'tryHint', 'run', 'itemsTitle', 'm_sessions', 'm_readiness', 'm_total_minutes', 'm_materials', 'w_no_partner', 'w_consent_not_granted', 'w_missing_attribution', 'w_no_community_review', 'w_missing_materials', 'w_fictional_data']


class TestPlan(unittest.TestCase):
    def test_demo_plan(self):
        r = plan(demo_project())
        self.assertEqual(r["metrics"], {"sessions": 4, "readiness": 100,
                                         "total_minutes": 240, "materials": 4})
        self.assertTrue(r["fictional"])
        self.assertTrue(r["can_share"])
        self.assertEqual([s["focus"] for s in r["sessions"]],
                         ["listen", "create", "review", "share"])

    def test_no_sharing_without_consent(self):
        p = demo_project(); p["consent"] = "pending"
        r = plan(p)
        self.assertNotIn("share", [s["focus"] for s in r["sessions"]])
        self.assertIn("reflect", [s["focus"] for s in r["sessions"]])
        self.assertFalse(r["can_share"])
        self.assertIn("consent_not_granted", r["warnings"])
        self.assertEqual(r["metrics"]["readiness"], 75)

    def test_readiness_blockers(self):
        score, parts, warnings = readiness({})
        self.assertEqual(score, 0)
        for code in ["no_partner", "consent_not_granted", "missing_attribution",
                     "no_community_review", "missing_materials"]:
            self.assertIn(code, warnings)

    def test_session_splitting_remainder(self):
        p = demo_project(); p["total_minutes"] = 150; p["session_minutes"] = 60
        r = plan(p)
        self.assertEqual([s["minutes"] for s in r["sessions"]], [60, 60, 30])

    def test_validation(self):
        for bad in [{"total_minutes": 0, "session_minutes": 60},
                    {"total_minutes": 60, "session_minutes": 120},
                    {"total_minutes": 60, "session_minutes": 60, "materials": "paper"}]:
            with self.assertRaises(ValueError):
                plan(bad)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo", "projeto.json"), encoding="utf-8") as f:
            r = plan(json.load(f))
        self.assertEqual(r["metrics"]["readiness"], 100)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertTrue(chart_svg().startswith("<svg"))


class TestTrilingual(unittest.TestCase):
    def test_page_selector_and_saved_preference(self):
        for frag in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "localStorage", "ara1374-lang"]:
            self.assertIn(frag, PAGE)

    def test_i18n_keys_in_three_languages(self):
        for key in KEYS:
            self.assertEqual(PAGE.count(f'"{key}":'), 3, key)

    def test_readmes_linked(self):
        def read(name):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                return f.read()
        en, pt, es = read("README.md"), read("README.pt-BR.md"), read("README.es.md")
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
        self.assertIn("README.md", pt); self.assertIn("README.md", es)
        self.assertIn("assets/demo.gif", en)


if __name__ == "__main__":
    unittest.main()
