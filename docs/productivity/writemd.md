# writemd

## What it does

Writes a standalone Markdown document into a file on disk. It adds what a quick answer lacks: a working table of contents, a numbered References section when there are sources, an optional version and changelog block, and an offer to split a long document into linked files. It writes in the language you use, asks about images and section prefixes only when they apply, and replies with the file path instead of pasting the document.

## When to reach for it

- You name a `.md` file or a path: "write `docs/setup.md` covering X".
- You ask to save a document in the repo or project.

For a shareable or editable document with no file format named, ask for a doc instead. Claude's `docs` skill handles it and exports to Word, PDF or Markdown. For Word files, use `docx`.

## Example prompts

> Write `docs/setup.md` covering local setup on Linux and macOS.

> Save this comparison in the repo as `docs/queue-options.md`, with sources.

## Common questions

**Does it fire for "write me a report on X"?** No. With no file or path named, `docs` is the better fit, and `writemd` stays out of the way.

**Why does it ask questions first?** Language, images, sources, length, metadata and section prefix change the output. It asks once, and skips anything the conversation already answered.

**Can I skip the metadata block?** Yes. It is the default: the document gets an H1 title only until you confirm a block.

## It's working if

- The file lands at the path you named (or a kebab-case name in the working directory) and the reply is a short summary.
- Every table of contents link jumps to a real heading.
- Every `[N]` citation links to a numbered reference entry, and the References section is absent when nothing is cited.
- You get a changelog row on each revision, never a silent overwrite.
