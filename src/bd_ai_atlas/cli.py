"""Zero-dependency CLI to search the BD AI Atlas provider dataset."""
import argparse, json, pathlib, sys

DATA = pathlib.Path(__file__).resolve().parents[2] / "data" / "providers.json"

def load(path=DATA):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))

def filter_providers(providers, query="", category=None, bangla=False, no_card=False):
    out = []
    for p in providers:
        if category and p["category"] != category:
            continue
        if bangla and p.get("bangla") is not True:
            continue
        if no_card and p.get("card_required") is not False:
            continue
        if query:
            hay = " ".join([p["name"], p["category"], p["free"], *p["models"]]).lower()
            if query.lower() not in hay:
                continue
        out.append(p)
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(prog="bd-ai-atlas", description="Find free AI APIs usable from Bangladesh")
    ap.add_argument("query", nargs="?", default="", help="search name, model or keyword")
    ap.add_argument("--category", help="llm, voice, speech, embedding, search, 3d, startup")
    ap.add_argument("--bangla", action="store_true", help="only providers with documented Bangla support")
    ap.add_argument("--no-card", action="store_true", help="only providers documented as no credit card")
    ap.add_argument("--json", action="store_true", help="output JSON")
    args = ap.parse_args(argv)
    results = filter_providers(load(), args.query, args.category, args.bangla, args.no_card)
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    if not results:
        print("No providers match. Try fewer filters.")
        return 1
    for p in results:
        bangla = {True: "Bangla: yes", False: "Bangla: no", None: "Bangla: not documented"}[p.get("bangla")]
        card = {True: "Card: required", False: "Card: no", None: "Card: not documented"}[p.get("card_required")]
        print(f"{p['name']} [{p['category']}] - {p['free']}")
        print(f"  Models: {', '.join(p['models'])}")
        print(f"  {bangla} | {card} | Verified: {p['verified']}")
        print(f"  {p['url']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
