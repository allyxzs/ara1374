import argparse
import json
import sys
from .core import chart_svg, demo_project, plan
from .server import serve

TITLES = {"en": "ARA 1374 — Indigenous Languages Atelier (fictional demo, 2026-12-17)",
          "pt": "ARA 1374 — Ateliê de Línguas Originárias (demo fictícia, 2026-12-17)",
          "es": "ARA 1374 — Taller de Lenguas Originarias (demo ficticia, 2026-12-17)"}


def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    print(f"{result['title']} · {result['audience']}")
    for item in result["items"]:
        print(f"- {item['title']} · {item['meta']}")
    m = result["metrics"]
    print(f"{m['sessions']} sessions · readiness {m['readiness']}/100 · "
          f"{m['total_minutes']} min · {m['materials']} materials · "
          f"can_share={result['can_share']} · warnings: {', '.join(result['warnings'])}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1374 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1374")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(plan(demo_project()), a.lang)
        elif a.cmd == "plan":
            if not a.arg:
                print("usage: ara1374 plan exemplo/projeto.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                show(plan(json.load(f)), a.lang)
        elif a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif a.cmd == "serve":
            serve()
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0
