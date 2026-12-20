# Repository Guidelines

## Project Structure & Module Organization

This repository supports technical English study through notes and small Python utilities. Read `README.md` before changing learning workflows; it defines sentence lookup, grammar analysis, vocabulary, and review conventions. Project-specific workflows live in `.codebuddy/skills/` and reusable prompts in `.codebuddy/commands/`. Scripts are in `scripts/`; top-level Python files handle IELTS vocabulary extraction and merging. Structured data is in `data/` (`words.json`, `books.json`, review logs, and per-book PDF indexes). Study notes and source materials are under `notes/`, including the isolated `notes/其它图书笔记/` collection. Small fixtures and exploratory checks are under `test/`. Do not treat PDFs, spreadsheets, indexes, or generated review files as source code.

## Build, Test, and Development Commands

There is no package build step or configured test runner. Run utilities from the repository root with Python, for example:

- `python scripts/sentence_lookup.py "sentence" --book --normalize` checks notes and searches the indexed book.
- `python scripts/build_pdf_index.py --info` reports index status; omit `--info` to build or refresh an index.
- `python scripts/review_reminder.py --check` previews due reviews without advancing review records.
- `python scripts/vocab_quiz.py` starts the vocabulary quiz.

For a targeted check, run the relevant script on a known fixture in `test/`. Avoid commands that rewrite indexes or review logs unless the task requires it.

## Coding Style & Naming Conventions

Follow the surrounding Python style: four-space indentation, descriptive `snake_case` names, UTF-8 text, and standard-library solutions where practical. Keep scripts focused on their existing command-line purpose. Use Markdown headings and the established dated-entry formats in notes. Preserve JSON validity and existing field names in `data/words.json`; keep book IDs lowercase and concise (such as `lkd`).

## Testing Guidelines

No formal framework or coverage threshold is configured. Existing files in `test/` are probes and fixtures rather than a uniform test suite. When changing a script, run that script's relevant command and inspect its output. For data or note changes, validate the affected JSON or Markdown structure and confirm unrelated entries remain intact.

## Commits and Pull Requests

Git history is not available in this checkout, so no repository-specific commit convention can be confirmed. Use a short imperative commit subject that names the area changed, such as `Fix chapter-scoped sentence lookup`. A pull request should summarize the user-facing workflow change, list validation commands and results, and include sample output when CLI behavior changes. Call out any modified learning data or generated indexes.

## Agent Instructions

Treat `README.md` and the relevant skill in `.codebuddy/skills/` as the source of truth for learning workflows. Before editing notes, check for duplicates and preserve the required source routing, date grouping, and entry format. Never claim a file was updated unless the write succeeded and the target content was checked.
