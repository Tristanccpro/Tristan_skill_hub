---
name: research-presentation-designer
description: Design, create, or improve research and academic presentations, slide images, and visual storylines with evidence-driven content, strict layout separation, coherent light-academic styling, and presentation QA. Use for group meetings, paper reviews, proposals, defenses, conference talks, engineering updates, industry collaboration, and academic tutorials. When a PPTX is requested, also use the available presentation/PPTX skill for artifact mechanics.
---

# Research Presentation Designer

科研 PPT 不是论文截图，也不是科技宣传片，而是将复杂研究压缩成一条可视化论证链。高级感来自信息秩序，而不是装饰数量。

## Start with the presentation contract

Infer from available context before asking questions. Establish audience, purpose, duration, language, deliverable, evidence sources, branding, and visual references. If omitted, default to 16:9, Chinese, `light_academic`, balanced-to-rich density, strict grid, card-based layout, no page numbers, and one central claim per slide.

Select the closest mode, then read its preset:

- Group/lab progress: [presets/research_progress.md](presets/research_progress.md)
- Paper or literature review: [presets/paper_review.md](presets/paper_review.md)
- Proposal, midterm, thesis defense, conference talk, or research pitch: [presets/academic_milestones.md](presets/academic_milestones.md)
- Engineering project or technical solution: [presets/engineering_project.md](presets/engineering_project.md)
- Industry/university collaboration: [presets/industry_collaboration.md](presets/industry_collaboration.md)
- Teaching, science communication, or mechanism explanation: [presets/academic_tutorial.md](presets/academic_tutorial.md)

Read only the relevant style guide. Use [styles/light_academic.md](styles/light_academic.md) by default. Use [styles/journal_infographic.md](styles/journal_infographic.md) for explanatory visual narratives and [styles/corporate_academic.md](styles/corporate_academic.md) for external collaboration or technical proposals.

## Workflow

1. Audit available PDFs, documents, prior decks, images, spreadsheets, Markdown, code, experimental plots, UI screenshots, and branding assets. Report what is usable and distinguish verified evidence from missing material.
2. Build the storyline for the allotted time. Use `What? -> So what? -> Now what?` and assign one memorable claim to each slide.
3. Produce a slide architecture before generation: slide role, claim, evidence, and layout type. Compress rather than shrink text.
4. Map each slide to a functional layout. Read the matching file in `layouts/` only when using that layout.
5. Generate or edit the requested artifact. Preserve real data, units, labels, and image proportions. Use authentic plots and screenshots before redrawn figures, explanatory illustrations, or decoration.
6. Render every slide/page and run [checks/qa.md](checks/qa.md). Iterate until there are no overlaps, clipping, illegible text, inconsistent branding, unsupported claims, or style breaks.

When the user asks for PPTX, slides, or a presentation artifact, follow the installed PPTX/presentation skill for file creation and render verification. When the user asks for standalone slide images or original illustrations, use the appropriate image-generation workflow while preserving this skill's narrative and visual constraints.

## Content and evidence rules

- Show workload through evidence: dataset counts, valid windows, completed experiments, metrics, plots, interfaces, milestones, and decisions. Do not claim “大量工作” or “进展显著” without evidence.
- Priority: real data > real screenshot/photo > faithful redraw > explanatory illustration > decoration.
- Never fabricate experimental curves, measurements, citations, UI states, or performance values. Clearly label schematic or conceptual visuals.
- A results slide should normally form `figure -> metric -> interpretation`.
- Titles should state the takeaway when evidence supports it, not merely name the topic.
- Separate summary, outlook, and closing slides. The closing slide is only a courteous ending and should echo the cover.

## Visual invariants

- Use 16:9 unless the user specifies otherwise.
- Keep a stable safe margin of roughly 3-5% and consistent card padding.
- Separate logic regions with whitespace, cards, subtle fills, borders, rules, or columns.
- Use clear L1-L5 hierarchy: page title, key finding/KPI, module title, body, caption/metadata.
- Prefer left/top alignment, equal columns, and repeated module boundaries.
- Keep chapter slides in the same design language as content slides.
- Place institution/organization branding consistently, typically at top-left, with restrained footer branding if requested.
- Use subtle scientific substrates only where useful; ordinary pages 5-15% opacity, chapter pages 10-25%, cover/closing 10-20%.
- Preserve aspect ratios. Crop deliberately; never stretch images.

## Never do

- Text-image, arrow-text, logo-title, or decoration-content overlap
- Elements outside the canvas or text clipped by containers
- Tiny text used to force excess content onto one slide
- Dark cyberpunk chapter slides inside an otherwise light deck
- Neon glow, metallic 3D text, ornamental formulas, meaningless English, or gratuitous gradients
- Too many floating boxes, competing focal points, or a different design language on every page
- AI-generated graphics presented as real experimental evidence
- A summary/outlook merged into the closing slide

## Layout router

- Many KPIs or status signals: [layouts/dashboard.md](layouts/dashboard.md)
- Process, system, or signal chain: [layouts/pipeline.md](layouts/pipeline.md)
- One decisive plot or interface: [layouts/big_figure.md](layouts/big_figure.md)
- Two approaches or alternatives: [layouts/comparison.md](layouts/comparison.md)
- Timeline, milestones, or next steps: [layouts/roadmap.md](layouts/roadmap.md)
- Section transition: [layouts/chapter.md](layouts/chapter.md)

For four parallel modules, use a disciplined 2x2 matrix. For one critical conclusion, use a large statement slide. For multiple papers, use a literature matrix. For causal or physiological explanation, use an infographic.
