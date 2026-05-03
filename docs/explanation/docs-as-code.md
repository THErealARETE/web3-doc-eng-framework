---
title: "The Docs-as-Code Philosophy"
description: "Why documentation should be engineered, not authored — and what that means in practice for a Web3 protocol."
---

# The Docs-as-Code Philosophy

Documentation that is written by hand, reviewed occasionally, and updated when someone remembers to is not a documentation system. It is a liability that happens to contain some useful information.

The Docs-as-Code philosophy applies software engineering discipline to the documentation problem: version control, automated validation, reproducible builds, and deployment pipelines. The output is documentation that cannot silently drift, because the pipeline won't let it.

---

## The Core Claim

**If a piece of documentation can go out of date without triggering a build failure, it will eventually go out of date.**

This is not a criticism of any individual's diligence. It is a systems observation. Manual processes accumulate exceptions. Deadlines create pressure to skip steps. People leave teams and take context with them.

Automation doesn't get tired. It doesn't forget. It runs the same check on every merge, regardless of how busy the sprint is.

---

## What Changes in Practice

| Traditional Approach | Docs-as-Code Approach |
| -------------------- | --------------------- |
| Docs written in a wiki or Google Doc | Docs written in Markdown, version-controlled alongside code |
| Updated when someone remembers | Updated in the same PR as the code change |
| Code examples maintained by hand | Code examples pulled from tested source files via snippets |
| One version of docs for all users | Versioned docs via `mike` — each release gets a permanent URL |
| No validation before publishing | CI pipeline: lint → frontmatter check → link check → build |
| Deployment is manual | Deployment is automatic on every merge to `main` |

---

## The Diátaxis Framework

This site's information architecture follows [Diátaxis](https://diataxis.fr/) — a systematic approach to organizing technical documentation by user need rather than by feature:

- **Tutorials** serve learners. They are complete, safe to follow, and teach through doing.
- **How-To Guides** serve practitioners. They solve a specific problem without teaching background theory.
- **Reference** serves users who know what they need. It is accurate, complete, and unsentimental.
- **Explanation** serves those who want understanding, not instruction.

Mixing these modes on a single page is one of the most common causes of confusing documentation. A tutorial that stops to explain architecture loses the learner. A reference page that starts with a narrative introduction frustrates the practitioner who just needs the function signature.

Enforcing the separation at the navigation level — as this framework does in `mkdocs.yml` — makes the distinction structural, not aspirational.

---

## Further Reading

- [Engineering the Source of Truth — Part 1](https://medium.com/@amuzu.benj/engineering-the-source-of-truth-automated-documentation-pipelines-in-the-web3-era-part-1-69dff9065796)
- [Building the Pipeline — Part 2](https://medium.com/@amuzu.benj/building-the-pipeline-automated-web3-docs-in-practice-part-2-57969402dbdb)
- [Diátaxis Framework](https://diataxis.fr/)
