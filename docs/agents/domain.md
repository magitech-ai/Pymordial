# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root — the workspace vocabulary (Pymordial core terms: `Controller`, `App`, `Device`, `Element`, `Screen`, `StateMachine`, `Blueprint`). If it doesn't exist, **proceed silently**.
- **`docs/adr/`** — one file per decision, `00NN-<slug>.md`. Read the ADRs that touch the area you're about to work in. If it doesn't exist, **proceed silently**.

If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them lazily when terms or decisions actually get resolved.

## File structure

Single-context repo:

```
/
├── GLOSSARY.md                    ← created lazily by /domain-modeling
├── docs/
│   ├── adr/                       ← created lazily by /domain-modeling
│   └── agents/                    ← this directory: per-repo agent configuration
└── src/pymordial/
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-0007 (event-sourced orders), but worth reopening because…_

Corrections are append-only: a superseding ADR names the one it replaces and marks it superseded — files are never rewritten in place.
