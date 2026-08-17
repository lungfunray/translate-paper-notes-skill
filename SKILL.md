---
name: translate-paper-notes
description: Translate an English academic paper into faithful Chinese, preserve its original structure, formulas, tables, figures, citations, and important English passages, add natural and objective analytical reading notes, and package everything as a standalone bilingual HTML document with a hide-English control and a scroll-synchronized indexed sidebar. Use when the user asks to translate, closely read, annotate, or make reusable study notes for an English paper or PDF, or asks to create, repair, or update the navigation and reading experience of an existing paper-translation HTML, especially when they want semantic paragraph grouping, embedded images, active-section highlighting, automatic table-of-contents scrolling, or the same style as the AgentDojo translation notes.
---

# Translate Paper Notes

Produce a faithful paper translation and analytical reading record, not a loose summary.

## Required resources

- For a PDF source, also use the available PDF skill and follow its extraction and visual-verification instructions.
- Read [references/style-guide.md](references/style-guide.md) before writing.
- Start from [assets/translation-notes-template.html](assets/translation-notes-template.html) unless the user provides an existing HTML whose style must be preserved.
- Run `scripts/validate_translation_html.py` on the final HTML.

## Workflow

### 1. Establish the source of truth

1. Locate the exact PDF and preserve the user's filenames unless a rename is requested.
2. Extract the complete text in reading order.
3. Render the PDF pages and visually inspect headings, columns, equations, tables, figures, captions, footnotes, and appendices.
4. Resolve extraction errors against the rendered PDF. Repair pagination hyphenation and OCR mistakes without silently changing the paper's meaning.
5. Record title, authors, venue, year, PDF filename, page count, and any version-specific details.

Never infer missing paper content from a survey note, abstract, or web page when the PDF is available.

### 2. Build a coverage map

Create an internal checklist containing every:

- numbered section and subsection;
- unnumbered front- or back-matter section;
- figure, table, equation, algorithm, code block, and prompt template;
- appendix and checklist;
- reference section.

Use the checklist to prevent omissions. Translate the paper body and requested appendices completely. Keep the bibliography untranslated unless the user requests otherwise.

### 3. Segment by meaning

Use the paper's heading hierarchy. Within each subsection:

- group one complete argumentative unit into a bilingual block;
- keep topic sentence, explanation, evidence, and immediate qualification together;
- merge tiny fragments, isolated labels, and one-line continuations with the following related paragraph;
- do not merge unrelated claims merely to make blocks longer;
- never create a standalone translation block for a bare marker such as “V1”, “Step 1”, or a short lead-in when it belongs to the next paragraph.

The default unit is a substantial paragraph or a short subsection, not an individual sentence.

### 4. Translate faithfully

For each semantic unit:

1. Preserve the cleaned English source.
2. Give a complete Chinese translation directly below it.
3. Preserve citations, symbols, variable names, mathematical relations, numerical values, qualifiers, and uncertainty.
4. Keep established technical terms in English on first use when useful, for example “间接提示注入（indirect prompt injection）”.
5. Preserve formulas in MathJax-compatible notation or as faithful images if reliable HTML rendering is unavailable.
6. Translate table and figure captions. Recreate compact tables as HTML; embed visually complex figures from the PDF.
7. Keep code, schemas, and attack prompts in the original language and add a Chinese explanation or aligned translation without altering executable content.

Do not summarize where the paper states a precise claim. Do not strengthen causal claims, generalize a benchmark result, or update historical model results without marking the addition as analysis.

### 5. Add reading notes

Insert a red `.integrated-note` block only after a meaningful group of source material. Notes should add analytical value through one or more of:

- research question and contribution;
- threat model, assets, trust boundaries, and attacker capabilities;
- vulnerability or causal chain;
- attack preconditions, mechanism, and external side effects;
- defense layer, guarantee strength, and failure conditions;
- metrics, baselines, experimental controls, and evidence strength;
- important numerical result and its proper interpretation;
- limitations, version effects, and threats to validity;
- connection to the user's research framework;
- reproducibility details and follow-up research questions.

Use natural, objective prose. State the analysis directly.

Avoid:

- repetitive first-person framing such as “我认为”“我觉得”“我需要”;
- reader-directed advice such as “你的综述应该”“建议你”“你可以”;
- labels such as “精读笔记” inside every note;
- praise, generic reactions, or restating the translation;
- presenting an interpretation as if it were the authors' claim.

Prefer formulations such as:

- “这一结果说明……，但不能直接推出……”
- “该威胁模型假设……，因此基准主要衡量……”
- “工具过滤改变了可达能力集合，比同一语义通道中的提示约束提供了更强的结构性保证。”

### 6. Add a concise final synthesis

End with structured summary cards covering the items that actually apply:

1. 一句话理解
2. 论文解决的问题
3. 最重要的方法创新
4. 威胁模型
5. 根本脆弱点
6. 攻击或行动链
7. 核心指标
8. 主要实验发现
9. 防御发现
10. 不能过度解读的结论
11. 与用户研究框架的对应关系
12. 证据强度
13. 可继续研究的问题
14. 复现实验思路

Use neutral headings and prose. Do not force all 14 cards when several would be empty or repetitive.

### 7. Package as standalone HTML

Produce one UTF-8 HTML file that:

- embeds CSS, JavaScript, and local images;
- works when copied to another computer;
- contains no dependency on a Markdown file;
- has a left sidebar containing only the English visibility button and table of contents unless the user requests more controls;
- highlights the section currently being read and automatically scrolls the sidebar so its active table-of-contents link stays visible while the body moves;
- hides or shows complete English blocks without affecting Chinese text;
- uses stable section IDs and valid table-of-contents anchors;
- prints cleanly;
- clearly distinguishes English, Chinese, paper metadata, and red analytical notes.

If the user asks for editable personal notes, explain the browser write limitation before choosing a persistence method. Do not imply that browser local storage modifies the original HTML file.

### 8. Verify

Perform all of the following before delivery:

1. Compare the coverage map with the final HTML.
2. Spot-check every table, figure, equation, percentage, dataset count, and model name against the PDF.
3. Confirm that references remain untranslated when requested.
4. Confirm that note blocks contain analysis rather than translation.
5. Search note and summary blocks for forced first-person or reader-directed language.
6. Run:

   `python scripts/validate_translation_html.py <output.html>`

7. Open the HTML in a browser, test the English toggle and every table-of-contents link, then scroll through several distant sections and confirm that the active link changes and remains visible inside the sidebar without moving the main page unexpectedly.
8. Visually inspect representative pages at desktop and narrow widths.
9. Report the output path and any intentionally omitted material.

Do not declare completion if the validator fails or if visual inspection reveals clipped figures, broken formulas, empty labels, dangling titles, or fragmented sections.
