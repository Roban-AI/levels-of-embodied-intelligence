#!/usr/bin/env python3
"""Extract the references actually cited by an English LaTeX manuscript.

Uses the Python standard library. It follows local input/include commands from
the selected root, retains citation locations, and parses nested BibTeX values.
The output is an import plan, not a claim of reading or verifying new papers.
No source files, dates, scientific summaries or public catalogue are modified.
"""
import argparse
from collections import OrderedDict
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit


def uncomment(text):
    return re.sub(r"(?<!\\)(?:\\\\)*%[^\n]*", lambda m: m[0][:m[0].index('%')], text)


def group(text, start, opening="{", closing="}"):
    if start >= len(text) or text[start] != opening:
        raise ValueError("Expected " + opening)
    depth, i = 1, start + 1
    while i < len(text):
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == opening:
            depth += 1
        elif text[i] == closing:
            depth -= 1
            if not depth:
                return text[start + 1:i], i + 1
        i += 1
    raise ValueError("Unclosed group at character " + str(start))


def bibtex(source):
    """Parse the braced/quoted values and string concatenation used by BibTeX."""
    entries, strings = OrderedDict(), {}
    strings.update(zip(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"),
                       ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")))
    pattern = re.compile(r"@([A-Za-z]+)\s*([({])")
    cursor = 0
    while True:
        match = pattern.search(source, cursor)
        if not match:
            break
        kind = match[1].lower()
        opening = match[2]
        body, cursor = group(source, match.end() - 1, opening, "}" if opening == "{" else ")")
        if kind in {"comment", "preamble"}:
            continue
        if kind == "string":
            key, fields_text = "", body
        else:
            if "," not in body:
                raise ValueError("BibTeX entry has no fields: " + body[:70])
            key, fields_text = body.split(",", 1)
            key = key.strip()
            if key in entries:
                raise ValueError("Duplicate BibTeX key: " + key)
        fields, i = {}, 0
        while i < len(fields_text):
            field = re.match(r"[\s,]*([\w-]+)\s*=\s*", fields_text[i:])
            if not field:
                if fields_text[i:].strip(" \r\n\t,"):
                    raise ValueError("Cannot parse field in " + key + ": " + fields_text[i:i + 90])
                break
            name = field[1].lower()
            i += field.end()
            values = []
            while i < len(fields_text):
                if fields_text[i] == "{":
                    value, i = group(fields_text, i)
                elif fields_text[i] == '"':
                    start, i, depth = i + 1, i + 1, 0
                    while i < len(fields_text):
                        if fields_text[i] == "\\":
                            i += 2
                            continue
                        if fields_text[i] == "{":
                            depth += 1
                        elif fields_text[i] == "}":
                            depth -= 1
                        elif fields_text[i] == '"' and depth == 0:
                            break
                        i += 1
                    if i == len(fields_text):
                        raise ValueError("Unclosed quoted field in " + key)
                    value, i = fields_text[start:i], i + 1
                else:
                    token = re.match(r"[^,#]+", fields_text[i:])
                    if not token:
                        raise ValueError("Missing field value in " + key)
                    value = token[0].strip()
                    i += token.end()
                    value = strings.get(value.lower(), value)
                values.append(value)
                while i < len(fields_text) and fields_text[i].isspace():
                    i += 1
                if i < len(fields_text) and fields_text[i] == "#":
                    i += 1
                    while i < len(fields_text) and fields_text[i].isspace():
                        i += 1
                    continue
                break
            fields[name] = "".join(values)
        if kind == "string":
            strings.update({name.lower(): value for name, value in fields.items()})
        else:
            entries[key] = {"key": key, "type": kind, "fields": fields}
    for entry in entries.values():
        parent = entries.get(entry["fields"].get("crossref"))
        if parent:
            entry["fields"] = {**parent["fields"], **entry["fields"]}
    return entries


ACCENTS = {"'": "\u0301", "`": "\u0300", '"': "\u0308", "^": "\u0302", "~": "\u0303",
           "=": "\u0304", ".": "\u0307", "u": "\u0306", "v": "\u030c", "H": "\u030b", "c": "\u0327"}
SYMBOLS = {"pi": "π", "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "tau": "τ",
           "theta": "θ", "lambda": "λ", "omega": "ω", "epsilon": "ε", "ast": "*", "times": "×",
           "LaTeX": "LaTeX", "TeX": "TeX", "textendash": "–", "textemdash": "—", "ae": "æ",
           "AE": "Æ", "oe": "œ", "OE": "Œ", "ss": "ß", "o": "ø", "O": "Ø", "l": "ł", "L": "Ł", "circ": "°"}


def plain(value):
    value = value.replace("---", "—").replace("--", "–")
    value = value.replace("\\\\", "\\")
    value = re.sub(r"\\(['`\"^~=\.])\s*\{?([A-Za-z])\}?",
                   lambda m: unicodedata.normalize("NFC", m[2] + ACCENTS[m[1]]), value)
    value = re.sub(r"\\([uvHc])(?:\s+|\{)([A-Za-z])\}?",
                   lambda m: unicodedata.normalize("NFC", m[2] + ACCENTS[m[1]]), value)
    value = re.sub(r"\\([A-Za-z]+)(?![A-Za-z])", lambda m: SYMBOLS.get(m[1], ""), value)
    value = re.sub(r"\\([&%#_{}$])", r"\1", value)
    value = value.translate(str.maketrans({"{": "", "}": "", "$": "", "~": " "}))
    value = value.replace("^°", "°").replace("^*", "*")
    value = re.sub(r"(?<=π)\*?_", lambda m: "*" if "*" in m[0] else "", value)
    return re.sub(r"\s+", " ", value).strip()


def active_text(source):
    """Exclude explicit inactive branches without pretending to be a TeX engine."""
    stack, output, cursor = [], [], 0
    for match in re.finditer(r"\\(iftrue|iffalse|else|fi)\b", source):
        active = all(stack)
        if active:
            output.append(source[cursor:match.start()])
        command = match[1]
        if command.startswith("if"):
            stack.append(command == "iftrue")
        elif command == "else" and stack:
            stack[-1] = not stack[-1]
        elif command == "fi" and stack:
            stack.pop()
        cursor = match.end()
    if all(stack):
        output.append(source[cursor:])
    return "".join(output)


def collect(manuscript, root_file):
    manuscript = manuscript.resolve()
    citations, files, bibliographies = OrderedDict(), [], []
    command = re.compile(r"\\(?P<name>input|include|bibliography|addbibresource|nocite|cite\w*|parencite|textcite|autocite|footcite)\b\*?")

    def visit(path, ancestors):
        path = path.resolve()
        if path in ancestors:
            raise ValueError("Recursive input: " + path.name)
        relative = path.relative_to(manuscript).as_posix()
        if relative.startswith(("sections_cn/", "tmp/", "output/")):
            raise ValueError("English root unexpectedly inputs " + relative)
        files.append(relative)
        source = active_text(uncomment(path.read_text(encoding="utf-8")))
        for match in command.finditer(source):
            i = match.end()
            while i < len(source) and source[i].isspace():
                i += 1
            while i < len(source) and source[i] == "[":
                _, i = group(source, i, "[", "]")
                while i < len(source) and source[i].isspace():
                    i += 1
            if i >= len(source) or source[i] != "{":
                continue
            argument, _ = group(source, i)
            name = match["name"]
            if name in {"input", "include"}:
                target = Path(argument if Path(argument).suffix else argument + ".tex")
                candidates = [manuscript / target, path.parent / target]
                target = next((candidate for candidate in candidates if candidate.is_file()), None)
                if target is None:
                    raise ValueError("Missing input in " + relative + ": " + argument)
                visit(target, ancestors | {path})
            elif name in {"bibliography", "addbibresource"}:
                for item in argument.split(","):
                    filename = item.strip()
                    bibliographies.append(manuscript / (filename if filename.endswith(".bib") else filename + ".bib"))
            else:
                section = list(re.finditer(r"\\(?:sub)*section\*?(?:\[[^\]]*\])?\{([^}]+)\}", source[:match.start()]))
                context = {"file": relative, "line": source.count("\n", 0, match.start()) + 1,
                           "section": plain(section[-1][1]) if section else "",
                           "text": plain(source[max(0, match.start() - 180):min(len(source), match.end() + len(argument) + 190)])}
                for key in argument.split(","):
                    citations.setdefault(key.strip(), []).append(context)
    visit(manuscript / root_file, set())
    return citations, list(dict.fromkeys(files)), list(dict.fromkeys(bibliographies))


def record(entry, contexts):
    fields = entry["fields"]
    title = plain(fields.get("title", ""))
    venue = plain(fields.get("booktitle", fields.get("journal", fields.get("howpublished", ""))))
    recorded_url = fields.get("url", "").replace("\\&", "&").replace("\\_", "_")
    if not recorded_url:
        embedded = re.search(r"https?://[^{}\s]+", fields.get("howpublished", ""))
        if embedded:
            recorded_url = embedded[0]
    doi = fields.get("doi", "").removeprefix("https://doi.org/").strip()
    eprint = fields.get("eprint", "").strip()
    if not eprint:
        found = re.search(r"(?:arxiv(?:\s+preprint)?\s*:?\s*|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5}(?:v\d+)?|[a-z.-]+/\d{7})", " ".join(fields.values()), re.I)
        if found:
            eprint = found[1]
    if not venue and eprint:
        venue = "arXiv"
    official = recorded_url
    if not official or urlsplit(official).netloc.lower() in {"github.com", "www.github.com", "huggingface.co"}:
        official = "https://doi.org/" + doi if doi else "https://arxiv.org/abs/" + eprint if eprint else recorded_url
    return {"key": entry["key"], "type": entry["type"], "title": title,
            "year": fields.get("year", ""), "venue": venue, "url": official,
            "recorded_url": recorded_url, "doi": doi, "eprint": eprint,
            "fields": fields, "contexts": contexts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manuscript", type=Path, required=True)
    parser.add_argument("--root", default="main.tex")
    parser.add_argument("--bbl", type=Path, help="Optional current compilation bibliography to compare")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    manuscript = args.manuscript.resolve()
    citations, files, sources = collect(manuscript, args.root)
    entries = OrderedDict()
    for source in sources:
        for key, entry in bibtex(uncomment(source.read_text(encoding="utf-8"))).items():
            if key in entries:
                raise ValueError("Duplicate bibliography key: " + key)
            entries[key] = entry
    if "*" in citations:
        wildcard = citations.pop("*")
        for key in entries:
            citations.setdefault(key, wildcard)
    missing = [key for key in citations if key not in entries]
    root_text = (manuscript / args.root).read_text(encoding="utf-8")
    version = re.search(r"\\newcommand\{\\PaperVersion\}\{(v[^ ]+)\s*\(([^)]+)\)\}", root_text)
    result = {"manuscript": {"version": version[1] if version else "", "date": version[2] if version else "", "root": args.root},
              "active_files": files, "bibliography_files": [source.relative_to(manuscript).as_posix() for source in sources],
              "cited": [record(entries[key], contexts) for key, contexts in citations.items() if key in entries],
              "uncited": [key for key in entries if key not in citations], "missing_keys": missing}
    if args.bbl:
        bbl = args.bbl.read_text(encoding="utf-8")
        bbl_keys = set(re.findall(r"\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}", bbl))
        result["bbl_comparison"] = {"only_source": sorted(set(citations) - bbl_keys), "only_bbl": sorted(bbl_keys - set(citations)), "bbl_count": len(bbl_keys)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(result['cited'])} cited references; {len(result['uncited'])} uncited entries; {len(missing)} missing keys; {len(files)} active source files.")
    if missing:
        raise SystemExit("Missing keys: " + ", ".join(missing))


if __name__ == "__main__":
    main()
