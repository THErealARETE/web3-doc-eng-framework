---
title: "Embed Source Code in Docs"
description: "How to pull live, compilable source code from /src directly into documentation pages using pymdownx.snippets."
---

# How to Embed Live Source Code in Docs

**Problem:** You have a code example in your documentation. The underlying library updates. The example in the docs silently breaks.

**Solution:** Don't maintain the code in the docs at all. Pull it directly from a real, tested source file using `pymdownx.snippets`.

---

## The Pattern

Instead of writing a code block in Markdown:

````markdown
```python
# Don't do this — it will drift
client = PolkadotClient(rpc="wss://rpc.polkadot.io")
```
````

Reference the actual file:

```markdown
--8<-- "src/examples/transfer.py"
```

MkDocs expands this at build time. The rendered page always reflects the current state of the source file.

---

## Embedding a Line Range

If you only need part of a file:

```markdown
--8<-- "src/dummy_logic.rs:1:20"
```

This embeds lines 1–20 only. Useful for pulling a single function without exposing internal implementation.

---

## Why This Works as a CI Gate

Because the snippet is resolved at build time, a broken import or a removed function causes the **MkDocs build to fail** — not a silent doc error that reaches users. The CI pipeline catches it before merge.

This is the core of treating documentation like code: the build is the test.
