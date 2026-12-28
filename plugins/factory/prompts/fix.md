# fix

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## main

The gate failed on round ${round}: read ${rel}/build/round-${round}.gate.md, fix what it shows, then report.

## checks

These acceptance checks in ${rel}/checks.md hold a command the read-only list refuses, so the factory can't run them before the landing and the person must: ${checks}. Rewrite each in a shape the list passes (your guidance's shapes for checks.md), or say in your report why no such shape can prove it; then report.
