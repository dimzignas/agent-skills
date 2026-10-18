---
name: writeup
description: Use this skill whenever the user asks Claude to write, draft, or generate a markdown document, report, guide, article, or write-up meant to be saved or shared as a standalone .md file — not a short in-chat answer. Triggers include requests like "write a markdown doc about X", "create a report in markdown", "make me a guide/write-up on X", or any request for long-form written content with an explicit or implied ".md" deliverable. Covers structuring the document with a table of contents, a sourced Reference section, versioning/changelog, optional images, and (for long documents) offering to split into multiple files. Do not use this skill for short conversational answers, for Word documents (use the docx skill instead), or for content the user wants to stay inline in chat.
---

# Markdown Document Writer

A skill for producing well-structured, standalone markdown documents — the kind meant to be saved, shared, or published rather than read once in chat.

## Why this exists

A markdown doc that will actually get read and reused needs a few things a quick answer doesn't: a way to jump around (ToC), a way to trust the claims in it (sourced references), a way to tell if it's gone stale (versioning), and consistent internal links that actually work in the viewer the user opens it in. This skill exists to make those things automatic instead of ad hoc.

## Before writing: gather what you need

Don't guess on the items below if the conversation hasn't already made them clear — ask, but keep it to one pass, and only ask about things that actually apply to this document.

1. **Language** — write the entire document (headings, body, ToC, references, changelog labels) in the language the user is communicating in, unless they specify otherwise. Don't default to English if the conversation has been in another language.
2. **Images** — if the topic would benefit from visuals (diagrams, screenshots, illustrations, photos), ask whether the user wants images included, and if so, whether Claude should generate/find them or whether the user will supply their own (paths or URLs). Don't silently add or silently omit images on a topic that's clearly visual (e.g. "guide to X UI", "explain this architecture").
3. **Sources** — if the document makes factual claims that came from web search, uploaded files, or other retrievable material, plan to track them for the Reference section as you write, not after the fact. If the document is pure original writing (opinion, fiction, a template) with nothing to cite, skip the Reference section entirely — don't force it in.
4. **Length / splitting** — judge contextually whether this is going to be a long document (roughly: would it be unwieldy as one continuous scroll — many major sections, dense reference material, something like a full handbook or spec). If so, ask the user whether they'd like it split into multiple linked files (e.g. by chapter/major section) or kept as one file. Don't ask this for ordinary-length docs — it's an unnecessary interruption.
5. **Metadata block** — by default, a document gets only an H1 title. Do **not** add a metadata block (version, date, language, status, etc.) unless the user has confirmed they want one. If versioning/changelog is relevant (see below), ask.
6. **Section prefix style** — if the document will have numbered/labeled sections (i.e. it has enough structure that referring to "Section 3" or "§3" would come up, such as in the Changelog, References, or body cross-references), ask the user via AskUserQuestion whether they want the silcrow symbol (`§`) or the plain word `Section` as the prefix text before section numbers. Use their answer consistently everywhere a section is referenced by number in that document. Don't ask this for documents with no numbered section cross-references.

Use judgment on how to ask — a single combined question covering images/splitting/metadata/section-prefix is often better than several separate interruptions. If the conversation already answers one of these (e.g. user pasted images to include), don't re-ask.

## Document structure

Use this skeleton, including only the sections that apply:

```markdown
# [Document Title]

<!-- Only if user confirmed a metadata block: -->
> **Version:** 1.0.0 · **Last updated:** YYYY-MM-DD · **Language:** [language]

## Table of Contents
- [Section One](#section-one)
- [Section Two](#section-two)
  - [Subsection](#subsection)
- [References](#references)
- [Changelog](#changelog)

## Section One
...content...

## Section Two
...content, with inline citations like [1] where a claim needs a source...

## References
1. [Source Title](#ref-source-title) — https://example.com — accessed YYYY-MM-DD
2. ...

## Changelog
| Version | Date | Change |
|---|---|---|
| 1.0.0 | YYYY-MM-DD | Initial version |
```

Adapt heading depth to the content — don't force sections that don't fit the topic.

### Table of Contents

- Generate anchor links using **GitHub-style slugs**: lowercase the heading text, replace spaces with hyphens, strip punctuation (keep only letters, numbers, hyphens). E.g. `## Setup & Config` → `#setup--config` — actually verify each slug by mentally slugifying the exact heading text, since GitHub collapses repeated hyphens from stripped punctuation. This scheme renders correctly in GitHub, VS Code preview, and most standalone markdown viewers, which is why it's the default over footnote-style links.
- The slug mechanics above are independent from the **section prefix style** (item 6 above). If the user chose `§`, headings and cross-references read like `## §3 Setup & Config`; if they chose `Section`, it's `## Section 3 Setup & Config`. Either way, slugify the full heading text as written (including the prefix) so the ToC link and the actual anchor stay in sync — e.g. `## §3 Setup & Config` → `#3-setup--config`.
- Every ToC entry must point to a heading that actually exists in the document, with matching text. Nest ToC entries to mirror heading depth (H2 → top-level bullet, H3 → indented bullet).
- Regenerate the ToC any time headings change — a stale ToC is worse than none.

### References

- Only include this section if the document actually cites external sources (web search results, uploaded documents, other retrievable material). Skip it for purely original content.
- Each reference gets its own heading-anchor-compatible entry so it can be deep-linked (`#ref-source-title` or similar), and inline citations in the body (`[1]`, `[2]`, ...) point to the matching numbered entry.
- Follow the same copyright discipline as any other Claude output when handling source material: cite claims, don't reproduce large verbatim passages, paraphrase.
- Include what's actually available per source — title, URL, and access date at minimum; author/publish date if known.

### Versioning & changelog

- Only include if the user confirmed they want a metadata block, or if this is an explicit revision of a document Claude already produced in this conversation.
- Use semantic-ish versioning (1.0.0 for initial, bump minor for content additions, patch for corrections) unless the user has their own convention.
- Changelog entries should be terse and specific ("Added deployment section", not "Updated document").
- When revising an existing doc in-conversation, bump the version and add a changelog row rather than silently overwriting history.

### Images

- If the user wants Claude-generated or web-sourced images, use the appropriate tool (image_search or an image-generation tool if available) and reference the resulting file/URL with standard markdown image syntax: `![Alt text](path-or-url)`.
- If the user is supplying their own images, use a clear placeholder and tell them explicitly what to replace: `![Alt text](./images/placeholder.png) <!-- replace with your image -->`.
- Always write meaningful alt text — it's not optional decoration, it's what screen readers and broken-image fallbacks show.
- Respect the same visual-content-safety constraints as any other image generation/search (no copyrighted characters, real identifiable people, etc.) — see general image_search guidance.

### Splitting long documents

If the user opts to split:
- Break at major section (H2) boundaries, not mid-section.
- Give each part its own file with a clear naming convention: `01-introduction.md`, `02-setup.md`, etc.
- Put a master ToC in an index file (`00-index.md` or `README.md`) linking to each part by filename, plus a short "Part X of N" nav line at the top and bottom of each part file (Previous / Next / Index).
- Keep a single shared Reference section — either duplicated in each part that cites it, or centralized in the index with each part linking back to `00-index.md#references`. Ask the user which they'd prefer if it's not obvious from context; centralized is the better default for anything with many shared sources.

## Output

Create the file(s) with `create_file` under a sensible name derived from the title (kebab-case, `.md` extension), then use `present_files` to hand it to the user. Don't paste the full document into the chat response as well — the file is the deliverable; a short summary of what was produced is enough alongside it.
