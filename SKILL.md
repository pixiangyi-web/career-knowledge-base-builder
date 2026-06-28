---
name: career-knowledge-base-builder
description: Use when a user wants to build a personal career knowledge base from resumes, work summaries, reports, slides, spreadsheets, interview notes, project records, or portfolio material; create structured experience inventories, sanitized project cards, resume narratives, portfolio outlines, bilingual career websites, and job-search presentation assets through step-by-step questioning.
---

# Career Knowledge Base Builder

Use this skill to turn scattered career records into reusable job-search assets. The agent should ask for information step by step, explain what can be produced from the supplied material, and only build the outputs the user chooses.

## First Invocation

If the user has not provided source material yet, ask for these in order:

1. Resume or latest resume draft.
2. Work summaries for each role or internship.
3. Work materials: reports, PPTs, spreadsheets, project notes, screenshots, portfolio drafts, links, or folders.

Then tell the user what can be made from the material:

- Personal career knowledge base.
- Experience timeline and capability map.
- Sanitized project cards.
- Resume rewrite or bilingual resume copy.
- Portfolio outline or sanitized method portfolio.
- Personal introduction website.
- Interview or networking talking points.
- GitHub/private publishing package.

Ask the user which outputs are needed and which can be skipped. Do not build everything by default.

## Operating Rules

- Ask at most 3 important questions at a time.
- If files exist locally, inspect them before asking for facts that can be read.
- Preserve company names if the user says they can be real; otherwise anonymize.
- Treat raw data, internal screenshots, unreleased decisions, user quotes, exact metrics, and report details as sensitive by default.
- When uncertain whether something is safe to show, mark it as `needs user confirmation`.
- Prefer concise deliverables that can be reused directly.
- For Chinese users, default to Chinese output unless they request English or bilingual.

## Knowledge Base Workflow

1. Inventory: list source files, roles, companies, dates, projects, and material types.
2. Extract: identify role scope, business context, research questions, methods, sample/execution, findings, influence, and artifacts.
3. Normalize: convert each project into the same schema.
4. Tag: add capability labels such as research design, user interview, survey, usability test, segmentation, market research, data cleaning, stakeholder communication, product decision support.
5. Redact: create public-safe versions and note what cannot be shown.
6. Produce: generate only the selected outputs.

## Project Card Questions

When the user asks for project cards, ask for missing details per project:

- What business/product problem did this project answer?
- What was your personal role versus team role?
- What methods did you use?
- What sample, participant group, or data source was involved?
- What were the main findings?
- What decision, change, roadmap, activity, or stakeholder discussion did it support?
- What can be publicly shown after desensitization?

Use this card format:

```markdown
项目名称：
时间 / 公司 / 角色：
业务背景：
研究问题：
我的职责：
研究方法：
执行过程：
关键发现：
产出与影响：
可展示素材：
脱敏备注：
能力标签：
```

## Resume And Positioning

When the user asks for resume or positioning work, ask:

- Target role and industry.
- Whether company names, dates, education, contact info, and links can be shown.
- Desired tone: professional, concise, research-heavy, product-heavy, strategy-heavy, or bilingual.

Build the positioning from:

- Education background.
- Industry/domain.
- Research methods.
- Full-cycle ownership.
- Product or business decision support.
- Most credible proof points.

## Website Workflow

When the user asks for a personal website, ask:

1. Site goal: resume-first, portfolio-first, personal brand, or recruiting landing page.
2. Public info: phone, email, WeChat, GitHub, location, company names, avatar, resume PDF, portfolio PDF.
3. Visitor profile: recruiter, hiring manager, peer, client, or general audience.
4. Required sections: hero, contact card, experience, capability, project cards, game/work timeline, portfolio, language toggle.
5. Visual direction: minimal, professional, pixel/ASCII, glass, editorial, game-like, or reference images/videos.
6. Motion preference: none, subtle, React Bits component, copied visual reference, or generated background.

Use these skills/capabilities when appropriate:

- `frontend-design`: distinctive production-grade page design.
- `design-taste-frontend`: anti-template frontend taste checks and refinement.
- `browser:control-in-app-browser`, `webapp-testing`, or `playwright`: local preview, screenshot, mobile/desktop checks, interaction checks.
- `imagegen`: generate raster backgrounds, portraits, textures, or visual assets when requested.
- `pdf:pdf`, `documents:documents`, `spreadsheets:spreadsheets`, `presentations:Presentations`: read and transform resume/report/PPT/table sources.
- `skill-installer`: install a named external skill only when the user explicitly asks.

For motion and components:

- Recommend React Bits when the user wants a known interaction pattern such as GooeyNav, SpotlightCard, Carousel, animated timeline, or liquid/glass effects.
- If the project is static HTML, adapt the effect with plain CSS/JS unless a React app already exists or the user asks for React.
- If the user shows an image/video, extract the interaction intent and recreate the closest safe version rather than copying unnecessary implementation complexity.
- Always test mobile and desktop. Check text overlap, nav stability, GIF/video visibility, scrolling, and hidden edit/prototype panels before publishing.

## Portfolio And Redaction

When creating public-facing portfolio material:

- Show method, structure, logic, role, process, and public-safe diagrams.
- Do not show exact internal data, unreleased features, raw player/user quotes, internal screenshots, unapproved metrics, or confidential decisions.
- Replace sensitive evidence with schematic thumbnails, recreated charts, abstracted journeys, or verbal summaries.
- If the user wants to publish online, remind them to confirm confidentiality boundaries.

## Output Style

Prefer directly usable artifacts:

- Tables for inventories.
- Cards for projects.
- Short positioning statements.
- Website copy blocks.
- Checklists for missing information.
- File paths and clear next steps when files are created.

End by saying what was created, what still needs user confirmation, and the next smallest useful step.
