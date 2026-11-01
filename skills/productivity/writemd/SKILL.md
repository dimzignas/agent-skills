---
name: writemd
description: Write a standalone Markdown document into a local or repo file. Use when the user names a .md file or path, or asks to save the document in the repo or project. For a shareable document with no file named, use docs. For Word files, use docx.
---

# Writeup

Produce a Markdown file that is easy to navigate, trustworthy and current. The file is the deliverable: write it to the path the user gave, else a kebab-case name derived from the title in the working directory. Reply with a short summary and the path, not the document.

## Before writing

Ask in one pass, only about what applies and the conversation has not already answered.

1. **Language.** Write everything (headings, body, ToC, references, changelog labels) in the language the user writes in, unless told otherwise.
2. **Images.** On a visual topic (a UI guide, an architecture explainer), ask whether to include images, and whether to generate or find them or whether the user supplies them.
3. **Sources.** When claims come from search, uploads or other retrievable material, record each source as you write. With nothing to cite, omit the References section.
4. **Length.** When the document would be unwieldy as one scroll (a handbook, a spec), ask whether to split it, then follow [references/splitting.md](references/splitting.md). Skip the question for ordinary length.
5. **Metadata.** Give the document an H1 title only. Add a metadata block (version, date, language, status) only when the user confirms.
6. **Section prefix.** When the document cross-references numbered sections, ask whether the prefix is `§` or the word `Section`, and use that answer everywhere.

## Structure

Include only the sections that apply. Adapt heading depth to the content.

```markdown
# [Document Title]

<!-- Only when the user confirmed a metadata block: -->
> **Version:** 1.0.0 · **Last updated:** YYYY-MM-DD · **Language:** [language]

## Table of Contents
- [Section One](#section-one)
  - [Subsection](#subsection)
- [References](#references)
- [Changelog](#changelog)

## Section One
Claim that needs a source [1](#ref-1).

## References
1. <a id="ref-1"></a>Source Title, https://example.com, accessed YYYY-MM-DD

## Changelog
| Version | Date | Change |
|---|---|---|
| 1.0.0 | YYYY-MM-DD | Initial version |
```

### Table of Contents

- Build each anchor as a GitHub slug: lowercase the heading, drop punctuation except hyphens, replace each space with a hyphen. `## Setup & Config` becomes `#setup--config`.
- With a section prefix, slug the full heading as written: `## §3 Setup & Config` becomes `#3-setup--config`.
- Point every entry at a heading that exists, nested to mirror heading depth (H2 top level, H3 indented).
- Regenerate the ToC whenever headings change. A stale ToC is worse than none.

### References

- Number entries, give each an `<a id="ref-N"></a>` anchor, and link each inline citation to it.
- List what each source offers: title, URL and access date at minimum, author and publish date when known.
- Paraphrase and cite. Quote only short passages.

### Versioning and changelog

- Include them only when the user confirmed a metadata block, or when revising a document you wrote earlier in the conversation.
- Version semver-style: 1.0.0 initial, minor for added content, patch for corrections, unless the user has their own convention.
- Write terse, specific rows ("Added deployment section", not "Updated document").
- On revision, bump the version and add a row. Keep the history.

### Images

- For generated or found images, reference the file or URL as `![Alt text](path-or-url)`.
- For user-supplied images, use a placeholder and say what to replace: `![Alt text](./images/placeholder.png) <!-- replace with your image -->`.
- Write meaningful alt text: it is what screen readers and broken-image fallbacks show.
