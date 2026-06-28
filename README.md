# Career Knowledge Base Builder

A Codex skill for turning scattered career materials into a structured career knowledge base and reusable job-search assets.

It is designed for people who have resumes, work summaries, reports, decks, spreadsheets, project notes, or portfolio material, but need help turning them into clear professional narratives, sanitized project cards, resume copy, portfolio outlines, and personal career websites.

## What It Does

- Builds a structured inventory from resumes and work records.
- Extracts roles, projects, methods, outcomes, artifacts, and capability tags.
- Converts projects into reusable case cards.
- Helps rewrite resume positioning and bilingual career copy.
- Creates sanitized portfolio outlines and public-safe project summaries.
- Guides personal website creation with section planning, visual direction, interaction references, and mobile/desktop checks.
- Asks step-by-step questions instead of assuming every output is needed.

## Typical Inputs

- Latest resume or resume draft.
- Work summaries for each role or internship.
- Reports, PPTs, spreadsheets, notes, screenshots, folders, or portfolio drafts.
- Public/private boundaries: what can be shown, anonymized, or must be removed.
- Target role, industry, language, and visual style.

## Typical Outputs

- Personal career knowledge base.
- Experience timeline and capability map.
- Sanitized project cards.
- Resume rewrite or bilingual profile copy.
- Portfolio outline or method portfolio.
- Personal introduction website.
- Missing-information checklist.

## How To Use

Invoke the skill in Codex:

```text
Use $career-knowledge-base-builder to turn my resume and work records into a career knowledge base.
```

The skill will first ask for source materials, then explain what can be produced from them. You choose which outputs to build.

## Privacy Defaults

The skill treats the following as sensitive by default:

- Raw data.
- Internal screenshots.
- Unreleased decisions.
- User/player quotes.
- Exact metrics.
- Confidential project names or schedules.

Public-facing outputs should show method, structure, process, role, and sanitized logic rather than confidential evidence.

## Website Guidance

For personal websites, the skill asks about:

- Site goal.
- Public contact information.
- Target visitor.
- Required sections.
- Visual direction.
- Motion or interaction references.

It can recommend React Bits-style interactions such as GooeyNav, SpotlightCard, Carousel, animated timelines, or glass/liquid effects. If the user provides screenshots or videos, the skill guides Codex to recreate the intent with the simplest suitable implementation.

## Repository Structure

```text
career-knowledge-base-builder/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── scripts/
    └── check_skill.py
```

## Validation

Run the lightweight check:

```bash
python3 scripts/check_skill.py
```

