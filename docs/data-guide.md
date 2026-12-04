# Research data

The [README paper list](../README.md#paper-list) is organized by technical topic.
The scientific datasets below retain the companion paper's separate system and
evidence records.

| File | Contents |
| --- | --- |
| [`resources.json`](../data/resources.json) | Paper entries and official resource links used in the README |
| [`topics.json`](../data/topics.json) | Technical categories and subcategories |
| [`systems.csv`](../data/systems.csv) | Selected systems, components and their recorded LoEI annotations |
| [`audit_decisions.csv`](../data/audit_decisions.csv) | Evidence for selected public improvement claims |
| [`breadth_triples.csv`](../data/breadth_triples.csv) | Task, embodiment and environment breadth, with its evidence basis |
| [`gates.json`](../data/gates.json) | Detailed operational criteria |

## Registry fields

`systems.csv` uses UTF-8 quoted CSV. `name` joins the corresponding `system` fields
in the audit and breadth tables. Its remaining columns record organization,
year, category, level, generality, embodiments, notes and primary-source links.

## Evidence labels

The framework's six conceptual levels are explained in the [README](../README.md#six-levels).
In the published paper ([arXiv:2612.05701](https://arxiv.org/abs/2612.05701)),
working annotations denote L1.5 (transitional between L1 and L2), **L3 candidate**
(`L3 cand.` / `C`, encoded as `2.5` in the machine-readable CSVs), `L3†`
(provisional, at most one gate relaxed), **Prototype** (`P`, encoded as `3p` in
the machine-readable CSVs for prospective mechanisms), and `n/a` for components.
Raw CSV files retain those machine-readable codes for script compatibility, and
these annotations are separate from technical topic labels.

The audit concerns a selected cohort rather than the whole field. An unlisted
system has no audit verdict. Preserve source dates, experimental scope and the
distinction between measured results and proxy descriptions when editing data.

The registry matrix is generated separately. Its manifest records the hash of
`systems.csv`; see [maintenance](maintaining.md) for regeneration commands.
