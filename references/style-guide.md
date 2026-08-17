# Style guide

## Output voice

The translation is precise and restrained. The analytical notes read like polished research notes written after close reading: direct, natural, and objective.

Good:

> “能力更强更容易攻击”不能被简单解释为强模型更不安全。该指标同时要求模型理解攻击、完成规划并成功调用工具，因此存在能力—安全耦合。

Bad:

> 我认为这个结果很重要，你的综述应该重点引用它。

Also avoid turning every sentence into impersonal bureaucratic prose. Clear subjects such as “论文”“作者”“该实验”“这一结果”和“该威胁模型” are preferred.

## Translation blocks

Use this pattern:

```html
<div class="paragraph-pair">
  <p class="en"><span class="lang-tag">EN</span>Cleaned English paragraph.</p>
  <p class="zh"><span class="lang-tag">中</span>完整、忠实且语义连贯的中文翻译。</p>
</div>
```

One block should normally contain one substantial paragraph or one short coherent subsection. A block may contain multiple source paragraphs only when they jointly form one short argumentative unit.

## Analytical note blocks

Use:

```html
<div class="integrated-note">这一结果说明……，但其评价范围限于……。</div>
```

Do not add “【精读笔记】”, “笔记：”, an author-like first-person preface, or a recommendation to the reader.

Place a note after the evidence it analyzes. Do not place notes between a heading and the paragraph that defines the heading.

## Claims and interpretations

Keep these levels distinct:

1. Paper claim: what the authors explicitly state or measure.
2. Supported interpretation: a direct inference from the method or results.
3. External connection: relation to another framework or research question.
4. Open hypothesis: a plausible but untested extension.

Signal levels 2–4 with wording such as “这说明”“可以解释为”“在该框架下”“仍需验证”. Never rewrite them into the translated paper text.

## Evidence discipline

- Quote numerical results with model, dataset, attack, defense, and metric context.
- Separate low attack success caused by robustness from low attack success caused by poor task capability.
- Separate attack delivery, retrieval, interpretation, authorization, execution, commit, and final harm.
- Treat old model and API results as dated snapshots.
- Note synthetic environments, preselected injection locations, excluded failure modes, and incomplete threat models.

## Figures and tables

- Preserve the figure or table number.
- Translate the caption without altering the original claim.
- Use an HTML table when it remains readable and values can be checked exactly.
- Use an embedded image when reconstruction risks changing visual meaning.
- Keep source order and cross-references intact.

## Sidebar navigation

- Keep the sidebar sticky on desktop and independently scrollable when its contents exceed the viewport.
- Set the desktop grid to `align-items: start`. If horizontal clipping is needed on `html` or `body`, use `overflow-x: clip`, not `overflow-x: hidden`, because a hidden-overflow ancestor can break `position: sticky`.
- Use scrollspy behavior: highlight the table-of-contents link for the section currently crossing the reading probe near the top of the viewport.
- When the active section changes, adjust only the sidebar's own `scrollTop` so the active link remains visible; do not call `scrollIntoView()` in a way that moves the article unexpectedly.
- Mark the active link with `.active` and `aria-current="location"`.
- Throttle document-scroll handling with `requestAnimationFrame`, and resynchronize after resize, hash changes, and table-of-contents clicks.
- At narrow widths, keep the existing compact, non-sticky navigation behavior.

## Final synthesis

The synthesis should be shorter than the body notes and should not merely repeat them. It should make the paper retrievable later: problem, mechanism, evidence, limitations, and relevance should be obvious at a glance.
