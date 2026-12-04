#!/usr/bin/env python3
"""Render the bilingual README and local badges from maintained resource data."""
import argparse
import html
import json
from pathlib import Path
import re
from catalog import load_catalog, paper_toc, paper_list

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = {"README.md": "README.md", "README.zh-CN.md": "README.zh-CN.md"}


def template_values(metadata, topics, resources):
    paper = metadata["paper"]
    news_items = metadata.get("news", [])
    bibtex_text = (ROOT / "citation.bib").read_text(encoding="utf-8").strip()
    return {
        "PAPER_VERSION": paper["version"],
        "PAPER_DATE": paper["date"],
        "PAPER_ARXIV_ID": paper["arxiv_id"],
        "PAPER_ARXIV": paper["arxiv"],
        "PAPER_TITLE": paper["title"],
        "PAPER_PDF": paper["pdf"],
        "REPOSITORY_URL": metadata["repository_url"].rstrip("/"),
        "PROJECT_URL": metadata["project_url"],
        "RESOURCES": str(sum(resource.get("kind", "paper") == "paper" for resource in resources)),
        "NEWS": "\n".join(f"- **{item['date']}** — {item['en']}" for item in news_items),
        "NEWS_ZH": "\n".join(f"- **{item['date']}** — {item['zh']}" for item in news_items),
        "BIBTEX": bibtex_text,
        "PAPER_TOC": paper_toc(topics),
        "PAPER_TOC_ZH": paper_toc(topics, "zh"),
        "PAPER_LIST": paper_list(topics, resources),
        "PAPER_LIST_ZH": paper_list(topics, resources, "zh"),
    }


def render_template(name, values):
    source = (ROOT / "templates" / name).read_text(encoding="utf-8")
    def replace(match):
        key = match.group(1)
        if key not in values:
            raise ValueError(f"Unknown placeholder {key} in templates/{name}")
        return values[key]
    return re.sub(r"\{\{([A-Z_]+)\}\}", replace, source).rstrip() + "\n"


def badge(label, value, color):
    """Local SVG badge; factual labels do not depend on GitHub being published."""
    left = max(48, len(label) * 7 + 18)
    right = max(42, len(value) * 7 + 18)
    width = left + right
    title = html.escape(label + ": " + value, quote=True)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="24" '
            f'viewBox="0 0 {width} 24" role="img" aria-label="{title}">\n'
            f'  <title>{title}</title>\n'
            '  <defs><clipPath id="badge-clip"><rect width="100%" height="24" rx="5"/></clipPath></defs>\n'
            '  <g clip-path="url(#badge-clip)">\n'
            f'    <path fill="#24364b" d="M0 0h{left}v24H0z"/>\n'
            f'    <path fill="{color}" d="M{left} 0h{right}v24H{left}z"/>\n'
            '  </g>\n'
            '  <g fill="#fff" text-anchor="middle" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">\n'
            f'    <text x="{left / 2:g}" y="16">{html.escape(label)}</text>\n'
            f'    <text x="{left + right / 2:g}" y="16">{html.escape(value)}</text>\n'
            '  </g>\n</svg>\n')


def outputs():
    metadata = json.loads((ROOT / "metadata.json").read_text(encoding="utf-8"))
    topics, resources = load_catalog(ROOT)
    values = template_values(metadata, topics, resources)
    result = {target: render_template(source, values) for target, source in TEMPLATES.items()}
    badges = {
        "paper": ("arXiv", values["PAPER_ARXIV_ID"], "#c83852"),
        "project": ("Project", "interactive", "#505763"),
        "contribute": ("Contributions", "welcome", "#c83852"),
        "catalog": ("Papers", values["RESOURCES"], "#505763"),
    }
    result.update({"assets/badges/" + name + ".svg": badge(*args) for name, args in badges.items()})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare generated files without writing")
    args = parser.parse_args()
    try:
        generated = outputs()
    except (OSError, KeyError, ValueError) as error:
        parser.exit(1, f"Cannot generate public documents: {error}\n")
    changed = []
    for name, expected in generated.items():
        path = ROOT / name
        if not path.exists() or path.read_text(encoding="utf-8") != expected:
            changed.append(name)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(expected, encoding="utf-8")
    if args.check and changed:
        print("Generated files out of date: " + ", ".join(changed))
        print("Run python3 scripts/generate_public.py and include the generated files.")
        return 1
    print(("Updated: " + ", ".join(changed)) if changed else "Generated public documents are synchronized.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
