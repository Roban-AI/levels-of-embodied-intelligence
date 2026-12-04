# Maintenance

Pull the latest `main` before editing and preserve local changes.

| Change | Source |
| --- | --- |
| Paper entries and official links | `data/resources.json` |
| Technical categories | `data/topics.json` |
| README introduction and layout | `templates/README.md`, `templates/README.zh-CN.md` |
| Paper version, news and citation | `metadata.json`, `CITATION.cff`, `citation.bib` |

All paper lists are rendered inside the README. Do not create a separate
catalogue file or per-topic folder. Keep the published list to titles,
publication details and useful links; supporting notes remain in the data.

```sh
python3 scripts/generate_public.py
python3 scripts/validate.py
python3 scripts/generate_public.py --check
```

These commands need Python 3.9+ and no third-party packages. Generation does not
fetch papers or change dates automatically. Read original sources before adding
technical descriptions; use the paper or official project to identify resources.

To expand the list from a synchronized English manuscript, first extract the
references actually cited by its active source files:

```sh
python3 scripts/paper_references.py --manuscript /path/to/manuscript --output /tmp/cited-references.json
```

The extractor follows `main.tex` and its inputs. It does not import unused
BibTeX entries or alter the manuscript. Match existing works before adding
entries, assign a technical category, and keep each BibTeX key in
`citation_keys`. Record the import version, cited keys and explained exclusions
under `manuscript_references`. Validation checks that every imported citation is
accounted for exactly once. Blogs, standards and duplicate implementation
citations should not inflate the paper count; books use a separate Book link.

Bibliographic entries may contain a title, publication details, source and URL
without a technical summary. This records an existing manuscript reference,
not a new full-paper review. Adding a technical summary still requires reading
the original work and recording that reading source. Add Code, Project, Data
and Model links only from the original paper or official author resources.

If `data/systems.csv` changes, also rebuild and inspect its matrix:

```sh
python3 -m pip install -r requirements-figures.txt
python3 scripts/make_levels_matrix.py
```

Commit source and generated files together. Preserve scientific evidence and
existing annotations when changing presentation. Internal source delivery is
separate from a public launch.
