<!-- Generated from templates/README.md. -->
<div align="center">

# Levels of Embodied Intelligence

**A Vision and Roadmap toward Self-Evolving Robots**

[English](README.md) · [简体中文](README.zh-CN.md)

[![arXiv](assets/badges/paper.svg)]({{PAPER_ARXIV}})
[![Project](assets/badges/project.svg)]({{PROJECT_URL}})
[![Papers](assets/badges/catalog.svg)](#paper-list)
[![Contribute](assets/badges/contribute.svg)](CONTRIBUTING.md)

[**arXiv Paper**]({{PAPER_ARXIV}}) · [**PDF**]({{PAPER_PDF}}) · [**Project Page**]({{PROJECT_URL}}) · [News](#news) · [Video](#video) · [Paper List](#paper-list) · [Citation](#citation)

</div>

In many robot systems, people still decide what experience to collect, when to learn, and which updates to retain. **Levels of Embodied Intelligence (LoEI)** treats a robot's ability to manage its own learning as part of embodied intelligence, alongside the breadth of tasks it can perform.

We take the **complete deployed system** as the unit of analysis. Lasting improvements can reside in policy weights, persistent memory, executable skills, tools, and code; the robot's body and hardware also shape what it can learn and do.

![Six levels of learning autonomy, from engineered control to improving the learning system.](assets/research-landscape.png)

<a id="news"></a>

## News

{{NEWS}}

<a id="video"></a>

## Overview video

https://github.com/user-attachments/assets/7b2e1d39-8644-4716-8516-3560e3b30ac4

<a id="six-levels"></a>

## Six levels of embodied intelligence

| Level | Name | Central distinction |
| :---: | --- | --- |
| **L0** | Scripted | Execute behavior specified by a fixed program or control law without a learned component. |
| **L1** | Specialist | Learn a bounded task family, including bounded online adaptation within that scope. |
| **L2** | Generalist | Generalize across tasks with a fixed pretraining repertoire; replanning and transient context do not establish lasting learning. |
| **L3** | Self-Practice | Turn operating experience into persistent, attributable capability gains against a matched control with bounded human help. |
| **L4** | Lifelong Intelligence | Self-initiate learning cycles to accumulate new skill families while independently verifying retention of earlier skills. |
| **L5** | Embodied AGI | Improve how future learning works (methods, models, data, evaluation, and hardware setup) with validation on the physical system. |

Our roadmap moves from **reliable improvement through operating experience**, to **long-term skill accumulation with retention**, and further toward **improving the learning system itself**—its methods, models, data, and hardware. L3–L5 describe research goals; placing a system requires evidence from its deployed learning process.

<a id="paper-list"></a>

## Related papers and code

The following papers and official resources support the technical directions discussed in the paper.

{{PAPER_TOC}}

{{PAPER_LIST}}

## Contributing

Missing a paper or an official implementation? [Open an issue]({{REPOSITORY_URL}}/issues/new?template=new_resource.yml) or send a pull request. Please read the original work and include its primary source and official links; see [CONTRIBUTING.md](CONTRIBUTING.md).

<a id="citation"></a>

## Citation

If our paper, taxonomy, or companion resources help your research, please cite **{{PAPER_TITLE}}** ([arXiv:{{PAPER_ARXIV_ID}}]({{PAPER_ARXIV}})):

```bibtex
{{BIBTEX}}
```

Also available as [citation.bib](citation.bib) and [CITATION.cff](CITATION.cff).

## License

Original code and documentation: [MIT](LICENSE). Paper, artwork and linked resources: [NOTICE](NOTICE).
