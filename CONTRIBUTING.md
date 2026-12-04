# Contributing

Suggestions and pull requests are welcome, in English or 中文.

- **Add a paper:** include its title, primary source, suitable category and any official Code, Project, Data or Model links.
- **Fix an entry:** point to the passage or broken link and suggest a correction.
- **Improve the repository:** concise edits to the README, figures or tools are welcome.

Open an [issue](https://github.com/Roban-AI/levels-of-embodied-intelligence/issues/new/choose)
or a [pull request](https://github.com/Roban-AI/levels-of-embodied-intelligence/compare).
You do not need to assign a LoEI level to recommend a work.

Read the full original work before adding a technical summary. Use your own
words, link official resources, and use formal publication details when available.

For direct edits, paper entries live in `data/resources.json`, categories in
`data/topics.json`, and README wording in `templates/`. Regenerate the README
and run the local validation:

```sh
python3 scripts/generate_public.py
python3 scripts/validate.py
```

All paper lists belong in the main README. Keep each entry short: title,
year/venue and available links. Detailed link notes stay in the source data.

欢迎推荐论文、补充官方代码，或纠正条目。附上原始论文和相关链接即可；新增技术总结前，
请完整阅读原文。不熟悉数据文件也可以先提 issue。

Original repository code and documentation use [LICENSE](LICENSE). Paper artwork
and linked works follow their own terms; see [NOTICE](NOTICE).
