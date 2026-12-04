"""Offline schema and Markdown rendering for the technical resource catalogue."""
from datetime import date
import html
import json
import re
from urllib.parse import urlsplit

ARTIFACTS = ("paper", "code", "project", "data", "model")
LABELS = {"paper": "Paper", "code": "Code", "project": "Project", "data": "Data", "model": "Model"}
STATUSES = {"available", "not_found", "not_checked", "unavailable"}


def text(value, language="en"):
    return value.get(language, value.get("en", "")) if isinstance(value, dict) else str(value)


def cell(value):
    return html.escape(str(value), quote=False).replace("|", "&#124;").replace("\n", "<br>")


def url(value):
    return value.replace("(", "%28").replace(")", "%29")


def http_url(value):
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    return parsed.scheme in {"https", "http"} and bool(parsed.netloc) and not any(c.isspace() for c in value)


def link_href(link):
    """A bibliography URL is not a claim that an artifact was newly checked."""
    if isinstance(link, str):
        return link if http_url(link) else None
    if isinstance(link, dict) and link.get("status") == "available" and http_url(link.get("url")):
        return link["url"]
    return None


def memberships(resource):
    return [{"topic": item} if isinstance(item, str) else item for item in resource["topics"]]


def load_catalog(root):
    topics = json.loads((root / "data/topics.json").read_text(encoding="utf-8"))["topics"]
    resources = json.loads((root / "data/resources.json").read_text(encoding="utf-8"))["resources"]
    errors = []
    topic_ids = set()
    subtopics = {}
    for topic in topics:
        identifier = topic.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier) or identifier in topic_ids:
            errors.append(f"Empty, invalid or duplicate topic ID: {identifier!r}")
        topic_ids.add(identifier)
        if not text(topic.get("title", "")).strip() or not text(topic.get("description", "")).strip():
            errors.append(f"{identifier}: topic needs a title and description")
        names = [item.get("id", "") for item in topic.get("subtopics", [])]
        if len(names) != len(set(names)) or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) for name in names):
            errors.append(f"{identifier}: invalid or duplicate subtopic ID")
        if any(not text(item.get("title", "")).strip() for item in topic.get("subtopics", [])):
            errors.append(f"{identifier}: subtopic needs a title")
        subtopics[identifier] = set(names)
    ids = set()
    for resource in resources:
        identifier = resource.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier) or identifier in ids:
            errors.append(f"Empty, invalid or duplicate resource ID: {identifier!r}")
        ids.add(identifier)
        for key in ("name", "title"):
            if not text(resource.get(key, "")).strip():
                errors.append(f"{identifier}: missing {key}")
        if not re.fullmatch(r"\d{4}", str(resource.get("year", ""))):
            errors.append(f"{identifier}: year needs four digits")
        if not resource.get("topics"):
            errors.append(f"{identifier}: missing technical classification")
        seen = set()
        for membership in memberships(resource):
            topic, subtopic = membership.get("topic"), membership.get("subtopic")
            if topic not in topic_ids or (subtopic and subtopic not in subtopics.get(topic, set())):
                errors.append(f"{identifier}: unknown topic/subtopic {topic}/{subtopic}")
            key = (topic, subtopic)
            if key in seen:
                errors.append(f"{identifier}: repeated classification {topic}/{subtopic}")
            seen.add(key)
        source = resource.get("source", {})
        bibliography_only = source.get("kind") == "manuscript-reference"
        if bibliography_only:
            keys = resource.get("citation_keys", [])
            if (not isinstance(keys, list) or not keys or
                    any(not isinstance(key, str) or not key.strip() for key in keys) or len(keys) != len(set(keys))):
                errors.append(f"{identifier}: bibliography entry needs distinct citation keys")
            if not http_url(source.get("url")) or not isinstance(source.get("version"), str) or not source["version"].strip():
                errors.append(f"{identifier}: bibliography entry needs its manuscript source and version")
            if resource.get("kind") not in {"paper", "book"}:
                errors.append(f"{identifier}: bibliography entry must identify paper or book")
        reading = resource.get("reading", {})
        if not bibliography_only or text(resource.get("summary", "")).strip():
            if reading.get("status") not in {"existing-paper-coverage", "primary-paper-read"} or not http_url(reading.get("source")) or not reading.get("location", "").strip():
                errors.append(f"{identifier}: technical descriptions need a primary-paper reading trace")
            if reading.get("status") == "existing-paper-coverage" and not http_url(reading.get("coverage_source")):
                errors.append(f"{identifier}: existing coverage needs its manuscript source")
            if reading.get("coverage_source") and not http_url(reading["coverage_source"]):
                errors.append(f"{identifier}: invalid manuscript coverage source")
        registry_names = resource.get("registry_names", [])
        if not isinstance(registry_names, list) or any(not isinstance(name, str) or not name.strip() for name in registry_names):
            errors.append(f"{identifier}: registry_names must be a list of names")
        links = resource.get("links", {})
        if not isinstance(links, dict):
            errors.append(f"{identifier}: links must be a mapping")
            links = {}
        if set(links) - set(ARTIFACTS):
            errors.append(f"{identifier}: unsupported resource link type")
        if not bibliography_only and set(links) != set(ARTIFACTS):
            errors.append(f"{identifier}: provide explicit paper/code/project/data/model link states")
        for kind, link in links.items():
            if bibliography_only and isinstance(link, str):
                if not http_url(link):
                    errors.append(f"{identifier}/{kind}: bibliography resource needs a valid URL")
                continue
            if not isinstance(link, dict):
                errors.append(f"{identifier}/{kind}: missing explicit link state")
                continue
            status = link.get("status")
            if "label" in link and (not isinstance(link["label"], str) or not link["label"].strip()):
                errors.append(f"{identifier}/{kind}: optional label must be non-empty text")
            if status not in STATUSES:
                errors.append(f"{identifier}/{kind}: unsupported link status")
            if status == "available" and not http_url(link.get("url")):
                errors.append(f"{identifier}/{kind}: available link needs a URL")
            if status != "available" and link.get("url") is not None:
                errors.append(f"{identifier}/{kind}: unknown artifact must not have a guessed URL")
            provenance = link.get("provenance", [])
            if not isinstance(provenance, list) or any(not http_url(source) for source in provenance):
                errors.append(f"{identifier}/{kind}: invalid provenance URL")
            if status in {"available", "not_found", "unavailable"}:
                try:
                    date.fromisoformat(link.get("verified_on", ""))
                except (TypeError, ValueError):
                    errors.append(f"{identifier}/{kind}: checked artifact needs a verification date")
                if not provenance:
                    errors.append(f"{identifier}/{kind}: checked artifact needs an official source")
                if status == "unavailable" and not link.get("note", "").strip():
                    errors.append(f"{identifier}/{kind}: unavailable artifact needs an explanation")
            elif status == "not_checked" and link.get("verified_on") is not None:
                errors.append(f"{identifier}/{kind}: unverified artifact must not have a verification date")
        if not link_href(links.get("paper")):
            errors.append(f"{identifier}: primary paper link is required")
    if errors:
        raise ValueError("Catalogue schema errors:\n  " + "\n  ".join(errors))
    return topics, resources



def paper_toc(topics, language="en"):
    return "\n".join(f'- [{cell(text(topic["title"], language))}](#{topic["id"]})' for topic in topics)


def publication(resource):
    venue = re.sub(r" \(PMLR \d{4}\)", "", resource.get("venue", ""))
    if re.match(r"arxiv\b", venue, re.I):
        return "arXiv, " + str(resource["year"])
    abbreviations = [
        ("CoRL", r"Conference on Robot Learning|\bCoRL\b", True),
        ("ICRA", r"International Conference on Robotics and Automation|\bICRA\b", True),
        ("IROS", r"International Conference on Intelligent Robots and Systems|\bIROS\b", True),
        ("RSS", r"Robotics:? Science and Systems|\bRSS\b", True),
        ("ICLR", r"International Conference on Learning Representations|\bICLR\b", True),
        ("NeurIPS", r"Neural Information Processing Systems|\b(?:NeurIPS|NIPS)\b", True),
        ("ICML", r"International Conference on Machine Learning|\bICML\b", True),
        ("CVPR", r"Computer Vision and Pattern Recognition|\bCVPR\b", True),
        ("ICCV", r"International Conference on Computer Vision|\bICCV\b", True),
        ("ECCV", r"European Conference on Computer Vision|\bECCV\b", True),
        ("AAAI", r"AAAI Conference on Artificial Intelligence|\bAAAI\b", True),
        ("IJCAI", r"International Joint Conference on Artificial Intelligence|\bIJCAI\b", True),
        ("EMNLP", r"Empirical Methods in Natural Language Processing|\bEMNLP\b", True),
        ("ACL", r"Annual Meeting of the Association for Computational Linguistics|\bACL\b", True),
        ("TMLR", r"Transactions on Machine Learning Research|\bTMLR\b", False),
        ("TPAMI", r"Transactions on Pattern Analysis and Machine Intelligence|\bTPAMI\b", False),
        ("PNAS", r"Proceedings of (?:the )?National Academy of Sciences|\bPNAS\b", False),
    ]
    for abbreviation, pattern, conference in abbreviations:
        if re.search(pattern, venue, re.I):
            years = re.findall(r"\b(?:19|20)\d{2}\b", venue)
            year = years[0] if years else str(resource["year"])
            result = abbreviation + (" " if conference else ", ") + year
            return result + (" (accepted)" if re.search(r"\baccepted\b", venue, re.I) else "")
    return venue if re.search(r"\d{4}", venue) else ", ".join(filter(None, (venue, str(resource["year"]))))


def paper_list(topics, resources, language="en"):
    lines = []
    for topic in topics:
        # Each paper appears once, under its primary technical category.
        selected = [item for item in resources if memberships(item)[0]["topic"] == topic["id"]]
        if not selected:
            continue
        lines += [f'<a id="{topic["id"]}"></a>', "", f'### {cell(text(topic["title"], language))}', ""]
        for item in sorted(selected, key=lambda row: (-int(row["year"]), row["name"].casefold())):
            links = []
            for kind in ARTIFACTS:
                link = item["links"].get(kind)
                href = link_href(link)
                if not href:
                    continue
                label = "Book" if kind == "paper" and item.get("kind") == "book" else LABELS[kind]
                if isinstance(link, dict):
                    label = link.get("label", label)
                links.append(f'[[{cell(label)}]]({url(href)})')
            links = " ".join(links)
            title = cell(item["title"]).replace("*", "&#42;").replace("_", "&#95;").replace("`", "&#96;")
            lines.append(f'- **{title}**. *{cell(publication(item))}*. {links}')
        lines += [""]
    return "\n".join(lines).rstrip()
