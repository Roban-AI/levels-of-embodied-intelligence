<!-- Generated from templates/README.zh-CN.md. -->
<div align="center">

# 具身智能分级

**迈向自进化机器人的愿景与路线图**

[English](README.md) · [简体中文](README.zh-CN.md)

[![arXiv](assets/badges/paper.svg)]({{PAPER_ARXIV}})
[![项目页面](assets/badges/project.svg)]({{PROJECT_URL}})
[![论文清单](assets/badges/catalog.svg)](#paper-list)
[![参与贡献](assets/badges/contribute.svg)](CONTRIBUTING.md)

[**arXiv 论文**]({{PAPER_ARXIV}}) · [**PDF**]({{PAPER_PDF}}) · [**项目页面**]({{PROJECT_URL}}) · [最新动态](#news) · [视频概览](#video) · [论文清单](#paper-list) · [引用](#citation)

</div>

在许多机器人系统中，收集什么经验、何时学习、保留哪些更新，仍由人来决定。**具身智能分级（LoEI）**把机器人管理自身学习的能力视为具身智能的一部分，与其能够胜任的任务广度一起考察。

我们关注的是**完整的部署系统**。持久改进可以发生在策略权重、持久记忆、可执行技能、工具和代码中；机器人的形态与硬件，也会影响它能学习什么、如何行动。

![学习自主性的六个等级：从工程化控制到改进学习系统。](assets/research-landscape.png)

<a id="news"></a>

## 最新动态

{{NEWS_ZH}}

<a id="video"></a>

## 视频概览

https://github.com/user-attachments/assets/7b2e1d39-8644-4716-8516-3560e3b30ac4

<a id="six-levels"></a>

## 具身智能的六个等级

| 等级 | 名称 | 核心区别 |
| :---: | --- | --- |
| **L0** | 预设程序 | 执行由固定程序或控制律预先规定的行为，不含学习组件。 |
| **L1** | 专才模型 | 学习范围明确的一类任务，包括该任务范围内的有界在线适应。 |
| **L2** | 通用模型 | 跨任务泛化，部署后能力集合保持冻结；临时重规划与瞬时上下文适应不构成持久学习。 |
| **L3** | 自主练习 | 将运行经验转化为持久、可归因的能力增益，并在有界人工协助下通过匹配对照检验。 |
| **L4** | 终身智能 | 主动发起学习周期以积累新的技能族，并独立核验原有技能依然可用。 |
| **L5** | 具身 AGI | 改进未来的学习方式（包括方法、模型、数据、评测与硬件配置），并在完整物理系统中验证。 |

这条路线从**利用运行经验实现可靠改进**出发，走向**长期积累技能并保留已有能力**，进一步探索**改进学习系统本身**，包括学习方法、模型、数据和硬件。L3—L5 描述研究目标，系统的具体分级仍需要部署过程中的证据支持。

<a id="paper-list"></a>

## 相关论文与代码

以下论文及官方资源，对应正文讨论的各条技术路线。

{{PAPER_TOC_ZH}}

{{PAPER_LIST_ZH}}

## 参与贡献

欢迎[推荐遗漏工作]({{REPOSITORY_URL}}/issues/new?template=new_resource.yml)、补充官方实现或直接提交 PR。请阅读原文，并附原始来源和官方资源链接，详见[贡献指南](CONTRIBUTING.md)。

<a id="citation"></a>

## 引用

如果我们的论文、分级框架或开源资源对您的研究有所帮助，请引用 **{{PAPER_TITLE}}**（[arXiv:{{PAPER_ARXIV_ID}}]({{PAPER_ARXIV}})）：

```bibtex
{{BIBTEX}}
```

亦提供独立引用文件：[citation.bib](citation.bib) · [CITATION.cff](CITATION.cff)。

## 许可

原创代码与文档使用 [MIT](LICENSE)；论文、插图和外部资源见 [NOTICE](NOTICE)。
