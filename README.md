# web3-doc-eng-framework

**A Showcase of Documentation Engineering for the Second Age of Polkadot.**

This repository is a working demonstration of the Docs-as-Code principles I apply in production documentation pipelines — built specifically to show what a Documentation Engineer who thinks like a software engineer looks like in practice.

It is not a template. Every file in this repository reflects a deliberate engineering decision.

---

## What This Demonstrates

| Principle | Implementation | Article |
|-----------|---------------|---------|
| DRY Documentation | `pymdownx.snippets` — shared content in `/includes`, referenced across pages | [Mastering DRY Documentation in MkDocs](https://medium.com/@amuzu.benj/mastering-dry-documentation-in-mkdocs-a056078ff93c) |
| Docs Versioning | `mike` — every protocol version gets its own URL, managed via git | [Managing the Multiverse: Clean Versioning in MkDocs with Mike](https://medium.com/@amuzu.benj/managing-the-multiverse-clean-versioning-in-mkdocs-with-mike-3421b599e3e8) |
| Automated Pipeline | GitHub Actions — lint, link-check, frontmatter validation, and Pages deploy on every merge | [Engineering the Source of Truth (Part 1)](https://medium.com/@amuzu.benj/engineering-the-source-of-truth-automated-documentation-pipelines-in-the-web3-era-part-1-69dff9065796) |
| Source-Code Embedding | Live Rust/Python snippets pulled directly from `/src` — no copy-paste, no drift | [Building the Pipeline (Part 2)](https://medium.com/@amuzu.benj/building-the-pipeline-automated-web3-docs-in-practice-part-2-57969402dbdb) |
| Information Architecture | Diátaxis framework — Tutorials, How-To, Reference, Explanation — enforced at the `mkdocs.yml` level | — |
| LLM Integration | CI gate that compiles AI-generated snippets before publishing | [Beyond Prompting: How LLMs Are Actually Changing Technical Documentation](https://medium.com/@amuzu.benj/beyond-prompting-how-llms-are-actually-changing-technical-documentation-8f45cd000c79) |
| Tested Documentation | Executable examples validated against real contract state | [Testing and Documentation: Brothers from the Same Mother](https://medium.com/@amuzu.benj/testing-and-documentation-brothers-from-the-same-mother-f0fca6ab13c3) |

---

## Repository Structure

```
web3-doc-eng-framework/
│
├── mkdocs.yml               # Site config: theme, extensions, Diátaxis nav, mike versioning
├── requirements.txt         # Pinned Python deps for reproducible builds
│
├── .github/
│   └── workflows/
│       └── docs-pipeline.yml  # CI: lint → validate → build → deploy
│
├── docs/                    # All published content (Diátaxis structure)
│   ├── index.md
│   ├── tutorials/
│   │   └── quick-start.md
│   ├── how-to/
│   │   └── embed-source-code.md
│   ├── reference/
│   │   └── api-reference.md
│   └── explanation/
│       └── docs-as-code.md
│
├── includes/                # Shared snippet files — the DRY layer
│   ├── warning.md
│   └── prerequisites.md
│
├── scripts/
│   └── validate_frontmatter.py  # CI script: fails build if frontmatter is missing
│
└── src/                     # Real source code embedded into docs
    ├── dummy_logic.rs
    └── examples/
        └── transfer.py
```

---

## Running Locally

```bash
pip install -r requirements.txt
mkdocs serve
```

Visit `http://127.0.0.1:8000`.

---

## Deploying a Version

```bash
# Deploy v1.0 and set it as the default
mike deploy 1.0 latest --update-aliases --push

# Preview all deployed versions
mike list
```

---

## CI Pipeline

Every push and pull request runs:

1. **Markdown lint** — enforces consistent style via `markdownlint`
2. **Link check** — catches dead internal and external links
3. **Frontmatter validation** — custom Python script; fails if any page is missing required metadata
4. **MkDocs build** — confirms the site compiles without errors
5. **Deploy** — on `main` merge only, pushes to GitHub Pages via `peaceiris/actions-gh-pages`

---

*Built by [THErealARETE](https://github.com/THErealARETE) — Documentation Engineer.*
