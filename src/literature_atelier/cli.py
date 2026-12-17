import argparse
import json
import sys

from .core import chart_svg, create_project, demo_input
from .server import serve

HEAD = {"en": "ARA 1334 — Literature Atelier (demo, 2026-12-17)",
        "pt": "ARA 1334 — Ateliê de Literatura (demo, 2026-12-17)",
        "es": "ARA 1334 — Taller de Literatura (demo, 2026-12-17)"}
LABELS = {
    "en": ("Title ideas", "Structure", "Daily prompts", "Revision checklist", "words"),
    "pt": ("Ideias de título", "Estrutura", "Prompts diários", "Checklist de revisão", "palavras"),
    "es": ("Ideas de título", "Estructura", "Prompts diarios", "Lista de revisión", "palabras"),
}


def show(plan, lang="en"):
    titles, structure, daily, checklist, words = LABELS.get(lang, LABELS["en"])
    tot = plan["totals"]
    print(HEAD.get(lang, HEAD["en"]) if plan["start_date"] == "2026-12-17"
          else f"ARA 1334 — {plan['title_ideas'][0]}")
    print(f"{plan['inspiration']['label']} · {plan['form_label']} · {plan['tone_label']} · "
          f"{plan['days']} days ({plan['start_date']} → {plan['end_date']}) · "
          f"{tot['total_words']} {words} · ~{tot['words_per_day']} {words}/day")
    if plan["constraints"]:
        print("Constraints: " + "; ".join(plan["constraints"]))
    print(f"\n{titles}:")
    for title in plan["title_ideas"]:
        print(f"  · {title}")
    print(f"\n{structure}:")
    for unit in plan["structure"]:
        print(f"  {unit['n']}. {unit['title']} — {unit['target_words']} {words}")
        print(f"     {unit['function']}")
    print(f"\n{daily}:")
    for day in plan["daily_prompts"]:
        print(f"  Day {day['day']:>2} {day['date']} [{day['phase_label']}] "
              f"{day['target_words']} {words} / {day['minutes']} min — {day['prompt']}")
    print(f"\n{checklist}:")
    for item in plan["checklist"]:
        print(f"  [ ] {item}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1334 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1334")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "create", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(create_project(demo_input(), a.lang), a.lang)
            return 0
        if a.cmd == "create":
            if not a.arg:
                print("usage: ara1334 create exemplo/projeto.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            show(create_project(data, a.lang), a.lang)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg(create_project(demo_input(), a.lang)))
            print("wrote", out)
            return 0
        if a.cmd == "serve":
            serve()
            return 0
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 2
