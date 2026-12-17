import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from literature_atelier.core import FORMS, chart_svg, create_project, demo_input
from literature_atelier.server import Handler
from literature_atelier.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_plan(self):
        p = create_project(demo_input())
        self.assertEqual(p["form"], "novella")
        self.assertEqual(p["totals"]["total_words"], 30000)
        self.assertEqual(len(p["title_ideas"]), 5)
        self.assertEqual(len(set(p["title_ideas"])), 5)
        self.assertEqual(len(p["structure"]), 8)
        self.assertEqual(len(p["daily_prompts"]), 14)
        self.assertEqual(p["daily_prompts"][0]["date"], "2026-12-17")
        self.assertEqual(p["end_date"], "2026-12-30")
        self.assertEqual(sum(u["target_words"] for u in p["structure"]), 30000)
        self.assertEqual(sum(d["target_words"] for d in p["daily_prompts"]), 30000)
        self.assertEqual(len(p["checklist"]), 8)
        self.assertIn("Machado de Assis", p["inspiration"]["label"])

    def test_deterministic(self):
        self.assertEqual(create_project(demo_input()), create_project(demo_input()))
        self.assertEqual(chart_svg(), chart_svg())

    def test_all_forms_and_aliases(self):
        for form, spec in FORMS.items():
            p = create_project({"theme": "a lighthouse keeper's last winter",
                                "form": form, "tone": "dark", "days": 7})
            self.assertEqual(len(p["structure"]), spec["units"], form)
            self.assertEqual(sum(u["target_words"] for u in p["structure"]),
                             spec["total_words"], form)
        self.assertEqual(create_project({"theme": "x", "form": "conto"})["form"],
                         "short_story")
        self.assertEqual(create_project({"theme": "x", "form": "peça"})["form"], "play")

    def test_constraints_string_and_phases(self):
        p = create_project({"theme": "letters", "form": "essay", "days": 30,
                            "constraints": "no footnotes; one image per section"})
        self.assertEqual(p["constraints"], ["no footnotes", "one image per section"])
        phases = [d["phase"] for d in p["daily_prompts"]]
        self.assertEqual(phases[0], "explore")
        self.assertIn("draft", phases)
        self.assertEqual(phases[-1], "polish")

    def test_validation_errors(self):
        bad = [{}, {"theme": "x", "form": "opera"}, {"theme": "x", "tone": "loud"},
               {"theme": "x", "days": 0}, {"theme": "x", "days": 91},
               {"theme": "x", "days": "14"}, {"theme": "x", "days": True},
               {"theme": "x", "session_minutes": 5},
               {"theme": "x", "start_date": "17/12/2026"},
               {"theme": "x", "constraints": ["a"] * 7},
               {"theme": "x", "constraints": [42]}]
        for data in bad:
            with self.assertRaises(ValueError, msg=str(data)):
                create_project(data)
        with self.assertRaises(ValueError):
            create_project({"theme": "x"}, lang="fr")

    def test_localized_plans(self):
        for lang, form_label in [("en", "novella"), ("pt", "romance curto"),
                                 ("es", "novela corta")]:
            p = create_project(demo_input(), lang)
            self.assertEqual(p["form_label"], form_label)
            self.assertEqual(len(p["checklist"]), 8)
            self.assertTrue(all(d["prompt"] for d in p["daily_prompts"]))

    def test_chart(self):
        svg = chart_svg()
        self.assertIn("ARA 1334", svg)
        self.assertIn("30000 words", svg)
        self.assertEqual(svg.count("<rect"), 15)  # background + 14 day bars

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/projeto.json"), encoding="utf-8") as fh:
            p = create_project(json.load(fh))
        self.assertEqual(p["totals"]["total_words"], 30000)


class TestServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()

    def test_health_demo_page(self):
        status, body = self.get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1334", "porta": 13340})
        _, body = self.get("/api/demo")
        self.assertEqual(json.loads(body)["agent"], "ara1334")
        _, body = self.get("/")
        self.assertIn("ara1334-lang", body)

    def test_create_and_error(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/create",
            data=json.dumps({"theme": "a river that remembers", "form": "collection",
                             "days": 10, "lang": "pt"}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            plan = json.loads(r.read())
        self.assertEqual(plan["form_label"], "coletânea")
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/create",
            data=b"{}", headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)


class TestTrilingual(unittest.TestCase):
    def test_page_dictionaries_same_keys(self):
        blocks = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.*?)\n?\}", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            blocks[lang] = set(re.findall(r'(\w+):"', m.group(1)))
        self.assertGreater(len(blocks["en"]), 30)
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        for needle in ["localStorage", "ara1334-lang", 'data-lang="en"',
                       'data-lang="pt"', 'data-lang="es"', "documentElement.lang"]:
            self.assertIn(needle, PAGE)

    def test_readmes_exist_and_link(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "127.0.0.1:13340"]:
                self.assertIn(link, txt, f"{f} missing {link}")


if __name__ == "__main__":
    unittest.main()
