"""Build and validate the directory list.

Reads data/diretorios.json (the only source of truth) and:

- validates every entry (unique id, required fields, allowed values);
- writes data/diretorios.csv;
- rewrites the generated tables inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "diretorios.json"
CSV_OUT = ROOT / "data" / "diretorios.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}

PRICING = {"free", "freemium", "paid", "commission", "partner", "official"}
LISTING = {"manual", "claim", "automatic", "official", "editorial"}
GROUPS = {"general", "niche"}
COUNTRIES = {"BR", "US", "ES", "PT", "MX", "AR", "CL", "GB", "DE", "FR", "IT", "CA", "JP", "PY", "INTL"}
REQUIRED = ("id", "name", "url", "country", "group", "category", "pricing", "listing", "priority", "notes")

LABELS = {
    "pricing": {
        "free": {"en": "Free", "pt": "Grátis", "es": "Gratis"},
        "freemium": {"en": "Freemium", "pt": "Freemium", "es": "Freemium"},
        "paid": {"en": "Paid", "pt": "Pago", "es": "De pago"},
        "commission": {"en": "Commission", "pt": "Comissão", "es": "Comisión"},
        "partner": {"en": "Partners only", "pt": "Só parceiros", "es": "Solo socios"},
        "official": {"en": "Free (official)", "pt": "Grátis (oficial)", "es": "Gratis (oficial)"},
    },
    "listing": {
        "manual": {"en": "Manual", "pt": "Manual", "es": "Manual"},
        "claim": {"en": "Claim", "pt": "Reivindicar", "es": "Reclamar"},
        "automatic": {"en": "Automatic", "pt": "Automático", "es": "Automático"},
        "official": {"en": "Official record", "pt": "Registro oficial", "es": "Registro oficial"},
        "editorial": {"en": "Editorial", "pt": "Editorial", "es": "Editorial"},
    },
    "head": {
        "en": "| Directory | Pricing | Listing | Priority | Notes |",
        "pt": "| Diretório | Modelo | Cadastro | Prioridade | Observação |",
        "es": "| Directorio | Modelo | Alta | Prioridad | Observación |",
    },
    "excluded_head": {
        "en": "| Site | Why it is not in the list |",
        "pt": "| Site | Por que ficou de fora |",
        "es": "| Sitio | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    cats = data["categories"]
    seen: set[str] = set()
    for d in data["directories"]:
        for key in REQUIRED:
            if key not in d:
                fail(f"{d.get('id', '?')}: missing field {key}")
        if d["id"] in seen:
            fail(f"duplicate id {d['id']}")
        seen.add(d["id"])
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d["id"]):
            fail(f"{d['id']}: id must be kebab-case")
        if not d["url"].startswith("https://"):
            fail(f"{d['id']}: url must start with https://")
        if d["pricing"] not in PRICING:
            fail(f"{d['id']}: pricing {d['pricing']!r} not in {sorted(PRICING)}")
        if d["listing"] not in LISTING:
            fail(f"{d['id']}: listing {d['listing']!r} not in {sorted(LISTING)}")
        if d["group"] not in GROUPS:
            fail(f"{d['id']}: group {d['group']!r} not in {sorted(GROUPS)}")
        if d["country"] not in COUNTRIES:
            fail(f"{d['id']}: country {d['country']!r} not in {sorted(COUNTRIES)}")
        if d["priority"] not in (1, 2, 3):
            fail(f"{d['id']}: priority must be 1, 2 or 3")
        if d["category"] not in cats:
            fail(f"{d['id']}: category {d['category']!r} not declared")
        for lang in ("en", "pt", "es"):
            if not d["notes"].get(lang):
                fail(f"{d['id']}: missing note in {lang}")
            if "|" in d["notes"][lang]:
                fail(f"{d['id']}: note in {lang} contains a pipe")
    for e in data["excluded"]:
        for lang in ("en", "pt", "es"):
            if not e["reason"].get(lang):
                fail(f"excluded {e['name']}: missing reason in {lang}")
    return data


def build_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "name", "url", "country", "group", "category", "pricing", "listing",
                "priority", "note_pt", "note_en", "note_es", "checked"])
    for d in data["directories"]:
        w.writerow([d["id"], d["name"], d["url"], d["country"], d["group"], d["category"],
                    d["pricing"], d["listing"], d["priority"], d["notes"]["pt"], d["notes"]["en"],
                    d["notes"]["es"], data["checked"]])
    return buf.getvalue()


def row(d: dict, lang: str) -> str:
    p = LABELS["pricing"][d["pricing"]][lang]
    lst = LABELS["listing"][d["listing"]][lang]
    return f"| [{d['name']}]({d['url']}) | {p} | {lst} | {d['priority']} | {d['notes'][lang]} |"


def tables(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for key, cat in data["categories"].items():
        items = [d for d in data["directories"] if d["category"] == key]
        items.sort(key=lambda d: (d["priority"], d["name"].lower()))
        lines = [LABELS["head"][lang], "|---|---|---|---|---|"] + [row(d, lang) for d in items]
        out[key] = "\n".join(lines)
    ex = [LABELS["excluded_head"][lang], "|---|---|"]
    for e in data["excluded"]:
        ex.append(f"| {e['name']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(ex)
    counts = {
        "total": len(data["directories"]),
        "br": sum(1 for d in data["directories"] if d["country"] == "BR"),
        "us": sum(1 for d in data["directories"] if d["country"] == "US"),
        "excluded": len(data["excluded"]),
    }
    summary = {
        "en": "| Section | Directories |\n|---|---|",
        "pt": "| Seção | Diretórios |\n|---|---|",
        "es": "| Sección | Directorios |\n|---|---|",
    }[lang]
    srows = [summary]
    for key, cat in data["categories"].items():
        n = sum(1 for d in data["directories"] if d["category"] == key)
        srows.append(f"| {cat[lang]} | {n} |")
    total_label = {"en": "Total", "pt": "Total", "es": "Total"}[lang]
    srows.append(f"| **{total_label}** | **{counts['total']}** |")
    out["summary"] = "\n".join(srows)
    return out


def render_readme(text: str, blocks: dict[str, str], path: Path) -> str:
    for name, body in blocks.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {CSV_OUT: build_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), tables(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    print(f"ok: {len(data['directories'])} directories, {len(data['excluded'])} excluded"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
