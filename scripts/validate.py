#!/usr/bin/env python3
"""Offline validation for reviewed data, generated resources, citations and links.

The default command needs only Python 3.9+ standard library and never writes.
--regen additionally regenerates the existing inventory figure (matplotlib is
optional) and checks its bytes against the prior files in the same environment.
"""
import argparse
import csv
from datetime import date
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
from catalog import load_catalog

ROOT = Path(__file__).resolve().parents[1]
COLUMNS = ["name", "org", "year", "category", "level", "generality", "embodiments", "notes", "links"]
AUDIT_COLUMNS = ["system", "unit", "p1_en", "p1_cn", "p2_en", "p2_cn", "hi_en", "hi_cn", "p5_en", "p5_cn", "verdict", "level_label", "stage_autonomy"]
BREADTH_COLUMNS = ["system", "level", "breadth_label", "task_families", "task_basis", "embodiments", "emb_basis", "environments", "env_basis", "source"]
LEVELS_OK = {"n/a", "3†", "3p"} | {str(i) for i in range(6)} | {f"{i}.5" for i in range(5)}
GEN_OK = {"narrow", "mid", "broad", "per-env", "n/a"}
VERDICTS = {"full", "provisional", "candidate", "fail"}


def read_csv(name, columns, errors):
    path = ROOT / "data" / name
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader(stream))
    if not rows or rows[0] != columns:
        errors.append(f"{name}: unexpected columns")
        return []
    result = []
    for number, values in enumerate(rows[1:], 2):
        if len(values) != len(columns):
            errors.append(f"{name}:{number}: {len(values)} cells, expected {len(columns)}")
        else:
            result.append(dict(zip(columns, values)))
    return result


def http_url(value):
    parsed = urlsplit(value)
    return parsed.scheme in {"https", "http"} and bool(parsed.netloc) and not any(c.isspace() for c in value)


def unique(rows, key, name, errors):
    names = set()
    for row in rows:
        value = row[key]
        if not value or value in names:
            errors.append(f"{name}: empty or duplicate {key}: {value!r}")
        names.add(value)


def validate_data(errors):
    rows = read_csv("systems.csv", COLUMNS, errors)
    audit = read_csv("audit_decisions.csv", AUDIT_COLUMNS, errors)
    breadth = read_csv("breadth_triples.csv", BREADTH_COLUMNS, errors)
    unique(rows, "name", "systems.csv", errors)
    unique(audit, "system", "audit_decisions.csv", errors)
    unique(breadth, "system", "breadth_triples.csv", errors)
    registry = {row["name"]: row for row in rows}
    for row in rows:
        name = row["name"]
        if row["level"] not in LEVELS_OK:
            errors.append(f"{name}: unsupported level {row['level']!r}")
        if row["generality"] not in GEN_OK:
            errors.append(f"{name}: unsupported breadth {row['generality']!r}")
        if not http_url(row["links"]):
            errors.append(f"{name}: invalid source URL")
        if any(not row[key].strip() for key in ("name", "year", "category", "level", "generality", "notes", "links")):
            errors.append(f"{name}: a required registry field is empty")
        if not re.fullmatch(r"\d{4}", row["year"]):
            errors.append(f"{name}: year must have four digits")
    for row in audit:
        name = row["system"].replace("π", "pi")
        if name not in registry or registry[name]["level"] != row["level_label"]:
            errors.append(f"audit/registry level mismatch: {name}")
        if row["verdict"] not in VERDICTS:
            errors.append(f"{name}: unsupported audit verdict")
        expected = {"full": "3", "provisional": "3†", "candidate": "2.5"}.get(row["verdict"])
        if expected and row["level_label"] != expected:
            errors.append(f"{name}: verdict and evidence annotation disagree")
    for row in breadth:
        name = row["system"]
        if name not in registry or registry[name]["level"] != row["level"]:
            errors.append(f"breadth/registry level mismatch: {name}")
        if not http_url(row["source"]):
            errors.append(f"{name}: invalid breadth source URL")
    # Gates are maintained independently; validation does not rewrite them.
    gates = json.loads((ROOT / "data/gates.json").read_text(encoding="utf-8"))
    if not isinstance(gates.get("gates"), dict):
        errors.append("data/gates.json: missing gate specification")
    print(f"Reviewed data: {len(rows)} registry rows, {len(audit)} audit rows, {len(breadth)} breadth rows.")


def heading_ids(text):
    ids = set(re.findall(r'\bid=["\']([^"\']+)["\']', text))
    counts = {}
    for title in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        title = re.sub(r"<[^>]*>", "", title).strip().lower()
        slug = "".join(c for c in title if c.isalnum() or c in {"_", "-", " "}).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        ids.add(slug + (f"-{count}" if count else ""))
    return ids


def authored_documents():
    # Preserve archived discovery digests as historical candidates, not curated docs.
    return sorted({*ROOT.glob("*.md"), *(ROOT / "docs").glob("**/*.md"),
                   *(ROOT / ".github").glob("**/*.md")})


def validate_catalog(errors):
    if (ROOT / "PAPERS.md").exists() or (ROOT / "papers").exists():
        errors.append("Keep the paper list inside README.md; separate catalogue outputs are not used")
    topics, resources = load_catalog(ROOT)
    with (ROOT / "data/systems.csv").open(encoding="utf-8", newline="") as stream:
        names = {row["name"] for row in csv.DictReader(stream)}
    for resource in resources:
        for name in resource.get("registry_names", []):
            if name not in names:
                errors.append(f"{resource['id']}: unknown registry name {name!r}; do not infer a placement")
    catalogue = json.loads((ROOT / "data/resources.json").read_text(encoding="utf-8"))
    reference_set = catalogue.get("manuscript_references", {})
    cited = reference_set.get("cited_keys", [])
    if not cited or len(cited) != len(set(cited)):
        errors.append("Manuscript reference keys must be non-empty and unique")
    assigned = [key for resource in resources for key in resource.get("citation_keys", [])]
    excluded = reference_set.get("excluded", [])
    excluded_keys = [item["key"] for item in excluded]
    accounted = assigned + excluded_keys
    if len(accounted) != len(set(accounted)):
        errors.append("A manuscript citation is assigned or excluded more than once")
    missing = set(cited) - set(accounted)
    extra = set(accounted) - set(cited)
    if missing or extra:
        errors.append(f"Manuscript coverage differs: missing={sorted(missing)}, extra={sorted(extra)}")
    if any(not item.get("reason", "").strip() for item in excluded):
        errors.append("Excluded non-paper citations need an explanation")
    for resource in resources:
        source = resource.get("source", {})
        if source.get("kind") == "manuscript-reference" and source.get("version") != reference_set.get("version"):
            errors.append(f"{resource['id']}: reference source version differs from the import")
    papers = sum(resource.get("kind", "paper") == "paper" for resource in resources)
    books = sum(resource.get("kind") == "book" for resource in resources)
    print(f"README paper list: {len(resources)} works in {len(topics)} categories.")
    print(f"Manuscript coverage: {len(cited)} citations; {papers} papers, {books} books, {len(excluded)} other sources.")


def validate_documents(errors):
    documents = authored_documents()
    private = ("/Users/", "gitlab.mm-lab.cn", "roban_gitlab", "overleaf.com/project/")
    for path in documents:
        content = path.read_text(encoding="utf-8")
        if path.name in {"README.md", "README.zh-CN.md"} and path.parent == ROOT:
            hero = content.find('](assets/research-landscape.png)')
            framework = content.find('<a id="six-levels"></a>')
            table = content.find('| **L0**')
            papers = content.find('<a id="paper-list"></a>')
            if not 0 <= hero < framework < table < papers:
                errors.append(f"{path.name}: lead with the paper illustration and framework before related papers")
            elif content[:table].count('<details>') != content[:table].count('</details>'):
                errors.append(f"{path.name}: the main framework must remain visible, not collapsed")
        if any(token in content for token in private):
            errors.append(f"{path.relative_to(ROOT)}: private workspace address in public copy")
        # Fenced code demonstrates syntax/paths rather than creating document links.
        text = re.sub(r"^```.*?^```[^\n]*", "", content, flags=re.M | re.S)
        links = re.findall(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", text)
        links += re.findall(r'(?:href|src)=["\']([^"\']+)["\']', text)
        for link in links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: link escapes checkout: {link}")
                continue
            if target.is_dir():
                if not url.fragment:
                    continue  # GitHub renders existing directories as browsable listings.
                target = target / "README.md"
            if not target.is_file():
                errors.append(f"{path.relative_to(ROOT)}: missing local target {link}")
            elif url.fragment and target.suffix.lower() == ".md":
                if unquote(url.fragment) not in heading_ids(target.read_text(encoding="utf-8")):
                    errors.append(f"{path.relative_to(ROOT)}: missing anchor {link}")
    print(f"Public document links: {len(documents)} files inspected offline.")


def validate_metadata(errors):
    metadata = json.loads((ROOT / "metadata.json").read_text(encoding="utf-8"))
    paper = metadata["paper"]
    if metadata["repository_url"] != "https://github.com/Roban-AI/levels-of-embodied-intelligence":
        errors.append("metadata.json: unexpected canonical repository")
    for value in [metadata["repository_url"], metadata["project_url"], paper["arxiv"], paper["pdf"]]:
        if not http_url(value):
            errors.append("metadata.json: invalid public URL")
    for value in [paper["date"], metadata["audit"]["cutoff"]]:
        date.fromisoformat(value)
    arxiv_id = paper.get("arxiv_id", "").strip()
    if not arxiv_id:
        errors.append("metadata.json: missing paper.arxiv_id")
    news = metadata.get("news", [])
    if not isinstance(news, list) or not news:
        errors.append("metadata.json: news must be a non-empty list")
    else:
        for item in news:
            date.fromisoformat(item["date"])
            if not str(item.get("en", "")).strip() or not str(item.get("zh", "")).strip():
                errors.append("metadata.json: each news item requires non-empty en and zh text")
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    preferred = cff.split("preferred-citation:", 1)[-1]
    for field, expected in [("title", paper["title"]), ("version", paper["version"]), ("year", paper["date"][:4])]:
        match = re.search(r"^  " + field + r":\s*(.+)$", preferred, re.M)
        if not match or match[1].strip().strip("\"'") != expected:
            errors.append(f"CITATION.cff: {field} does not match metadata")
    if len(re.findall(r"^\s*(?:-\s*)?family-names:", preferred, re.M)) != len(paper["authors"]):
        errors.append("CITATION.cff: author count differs from metadata")
    bib = (ROOT / "citation.bib").read_text(encoding="utf-8")
    if paper["title"] not in bib:
        errors.append("citation.bib: paper title differs from metadata")
    if arxiv_id and (arxiv_id not in cff or arxiv_id not in bib):
        errors.append("Citation files must match metadata.json arxiv_id")
    for label, text in [("metadata.json", json.dumps(metadata)), ("CITATION.cff", cff), ("citation.bib", bib)]:
        if "Huixuan" in text:
            errors.append(f"{label}: retired author name found")


def validate_figures(errors, regenerate):
    manifest = ROOT / "figures/levels_manifest.json"
    if not manifest.exists():
        errors.append("Missing figure manifest; run scripts/make_levels_matrix.py")
        return
    recorded = json.loads(manifest.read_text()).get("systems_csv_sha256")
    actual = hashlib.sha256((ROOT / "data/systems.csv").read_bytes()).hexdigest()
    if recorded != actual:
        errors.append("Stale figure: registry changed; regenerate the matrix and commit figures together")
    figures = [ROOT / "figures" / ("levels_matrix." + ext) for ext in ("png", "pdf")]
    for path in figures:
        if not path.is_file():
            errors.append(f"Missing {path.relative_to(ROOT)}")
    if regenerate:
        if importlib.util.find_spec("matplotlib") is None:
            errors.append("--regen needs optional requirements-figures.txt; default validation has no dependencies")
            return
        before = {path: path.read_bytes() for path in figures if path.is_file()}
        subprocess.run([sys.executable, str(ROOT / "scripts/make_levels_matrix.py")], cwd=ROOT, check=True)
        if any(path.read_bytes() != data for path, data in before.items()):
            errors.append("Figure bytes changed on regeneration; inspect and commit the new figures. Byte checks require the same rendering environment.")
    print("Figure manifest checked against the exact registry bytes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regen", action="store_true", help="Regenerate inventory figure and compare its bytes")
    args = parser.parse_args()
    errors = []
    try:
        validate_data(errors)
        validate_catalog(errors)
        validate_metadata(errors)
        validate_documents(errors)
        validate_figures(errors, args.regen)
        generated = subprocess.run([sys.executable, str(ROOT / "scripts/generate_public.py"), "--check"], cwd=ROOT)
        if generated.returncode:
            errors.append("Generated README or badges differ from their local sources")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        errors.append(str(error))
    if errors:
        print(f"FAIL: {len(errors)} issue(s)")
        for error in errors:
            print("  " + error)
        return 1
    print("PASS: reviewed data, generated docs/badges, citations, local links and figure freshness.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
