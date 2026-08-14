---
type: overview
title: "SCHEMA - The Graph Contract"
description: "The maintainer contract for the Neo4j-backed knowledge base: storage model, labels, relationship types, the universalization rule, and the import/export/lint workflow."
tags: [meta, schema, contract, neo4j]
updated: 2026-08-07
---

# SCHEMA — The Graph Contract

This file is the **contract** every page in this bundle obeys. It is written for
the LLM that maintains the wiki (and any human reviewing it). If you are an
agent ingesting a transcript or answering a question, **read this first, then
`index.md`.**

This bundle is an [Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog)
(OKF v0.1) bundle: a synthesized, densely cross-linked graph of concepts and
entities mined from a channel's long-form YouTube catalog. Unlike a classic OKF
bundle, **the storage lives in Neo4j**: pages are nodes, cross-links are typed
edges, and the markdown tree is the interchange format produced and consumed by
`scripts/`.

## 1. What this bundle is (and is not)

- **Is:** a synthesized knowledge base. It is optimized **first for an agent**
  navigating by index + links (or graph queries), **second for a human** reading
  top to bottom.
- **Is not:** a transcript dump, a per-video blog, or a vector database. There
  is no embedding index; **the graph IS the search index**.
- **Scope:** long-form videos only. Shorts and livestreams are out of scope.
  See [roadmap.md](roadmap.md).
- **Universal:** no proper names of the original creator appear anywhere; the
  channel persona is "el usuario" (see §7).

## 2. Storage model

Every non-index `.md` page in the bundle is one node:

```text
(:KBNode {id})                # unique id = bundle path minus .md
   ├─ :Concept                # type: concept
   ├─ :Entity                 # type: entity  (subtype: tool|person|organization)
   ├─ :Source                 # type: source
   ├─ :RawTranscript          # type: raw-transcript
   └─ :Overview               # everything else (overview, .claude tooling, ...)
```

Node properties:

| Property | Meaning |
|---|---|
| `id` | path within the bundle minus `.md` (`concepts/the-piv-loop`, `entities/tools/claude-code`, `sources/<slug>`, `raw/<slug>`). **The path is the identity; ids are stable, never renamed casually.** |
| `fm` | YAML frontmatter, stored **verbatim** (byte-exact round-trip) |
| `body` | markdown body after the frontmatter, stored **verbatim** |
| `title`, `description` | mirrors of the frontmatter fields, used to generate indexes and lint |
| `subtype` | Entity only: `tool` \| `person` \| `organization` |
| `duration` | Source/RawTranscript only, used by the raw index |

`index.md` files are **generated, never stored**: `export.js` regenerates the
seven sub-indexes from the graph + `scripts/taxonomy.json` (the root `index.md`
is hand-authored and static).

## 3. Relationship types

Edges are created from relative markdown links; the **`## Heading` the link
sits under decides the type** (untyped OKF links, typed in the graph):

| Heading | Relationship |
|---|---|
| `## Prerequisites` | `-[:PREREQUISITES]->` |
| `## Builds on` | `-[:BUILDS_ON]->` |
| `## Part of` | `-[:PART_OF]->` |
| `## Contrasts with` | `-[:CONTRASTS_WITH]->` |
| `## Implemented by` | `-[:IMPLEMENTED_BY]->` |
| `## Realizes` | `-[:REALIZES]->` |
| `## Works with` | `-[:WORKS_WITH]->` |
| `## Tools` | `-[:TOOLS]->` |
| `## Related` | `-[:RELATED]->` |
| `## Sources` | `-[:SOURCES]->` |
| `## Concepts covered` | `-[:CONCEPTS_COVERED]->` |
| `## Entities` | `-[:ENTITIES]->` |
| `## Key moments` | `-[:KEY_MOMENTS]->` |
| `## How it works` | `-[:HOW_IT_WORKS]->` |
| any other heading | `-[:RELATED]->` (fallback) |

Frontmatter also produces edges:

- `videos: [a, b]` → `-[:SOURCES]->` edges to `sources/<slug>` (provenance).
- `raw: "../raw/<slug>.md"` → `-[:HAS_RAW]->` edge Source → RawTranscript.

Links inside fenced or inline code are **not** edges (they are examples). Links
to `index.md` files are navigation, not edges.

**Bidirectional by convention:** if page A links to B under a typed heading, B
links back to A. `lint.js` reports orphan pages so this stays honest.

## 4. Page types & frontmatter schemas

All dates are ISO `YYYY-MM-DD`. `videos` lists the source slugs that taught the
item (provenance).

**Concept** (`concepts/<id>.md`)
```yaml
---
type: concept
title: "The PIV Loop"
description: "One-sentence definition used verbatim in index listings and search snippets."
tags: [workflow, planning, core]
videos: [complete-agentic-coding-workflow, principled-agentic-engineer]
created: 2026-07-21
updated: 2026-07-21
---
```

**Entity** (`entities/{tools,people,organizations}/<id>.md`) — add `resource` for
a canonical URL/repo/homepage:
```yaml
---
type: entity
subtype: tool        # tool | person | organization
title: "Claude Code"
description: "Anthropic's terminal-based agentic coding tool; el usuario's primary driver."
resource: "https://www.anthropic.com/claude-code"
tags: [coding-agent, anthropic]
videos: [claude-code-hidden-features, claude-code-2000-hours]
created: 2026-07-21
updated: 2026-07-21
---
```

**Source** (`sources/<slug>.md`) — one per video:
```yaml
---
type: source
title: "Why the Best AI Coding Tools Abandoned RAG (And What They Use Instead)"
description: "One-sentence framing of the video's thesis."
youtube_id: 60G93MXT4DI
url: https://www.youtube.com/watch?v=60G93MXT4DI
slug: why-ai-coding-abandoned-rag
published: 2026-05-14
duration: "14:52"
recency_rank: 19
raw: "../raw/why-ai-coding-abandoned-rag.md"
tags: [rag, retrieval]
created: 2026-07-21
updated: 2026-07-21
---
```

**Overview** (`roadmap.md`, `SCHEMA.md`, `README.md`, `docs/*.md`):
`type: overview`.

**Raw transcript** (`raw/<slug>.md`): `type: raw-transcript`,
`immutable: true` — machine-written; never hand-edited.

## 5. Universalization rule (persona)

No proper name of the original creator exists in the bundle. `universalize.js`
(and `import.js` on the way in) replace every name-shaped token
`\bCole Medin\b` / `\bCole\b` with the persona `el usuario` (`PERSON` in
`scripts/lib.js`). URLs, code fences, inline code and handles like `coleam00`
are protected and left untouched. For this bundle (sec2john) the rule is
inactive until the creator's name appears in content; the channel handle
`@sec2john` is a handle and therefore protected. Change `PERSON`/`NAME_RE` and
re-run `universalize.js` + `import.js` to re-tune.

## 6. Atomicity, synthesis, and the page-creation threshold

- **One topic per page, captured in full.** Split a page past ~800-1000 words of
  distinct subtopics; merge two pages that cover the same thing.
- **Mine, don't mirror.** Never one page per video. Each transcript feeds many
  pages; each durable concept/entity is **one** page synthesizing *all* the
  videos that discuss it (each cited under `## Sources`).
- **Page-creation threshold = link-worthiness / reuse.** Give something its own
  page when it is linked-to from >=2 places or recurs across >=2 videos. Below
  that bar: a mention or an attribute inside a parent page.
- **Contradictions are flagged, never silently resolved.** If two videos
  conflict, add a `> **Contradiction:**` note on both pages citing the two
  sources and the date. (Views that *evolve* over time are narrated, not
  flagged.)

## 7. Ingestion workflow (reproducible)

1. The immutable `raw/<slug>.md` is produced from the source database (see
   roadmap for the source), then `node scripts/universalize.js` keeps the
   bundle persona-neutral.
2. `node scripts/import.js` loads the bundle into Neo4j (wipe + rebuild;
   idempotent; warns on broken links and dangling `videos:` entries).
3. Write/refresh the `sources/<slug>.md` summary; create or update the
   concept/entity pages; wire typed links both directions.
4. Re-import and run `node scripts/lint.js`; fix everything it reports.
5. `node scripts/export.js` writes the graph back to the bundle (round-trip);
   append to [log.md](log.md).

## 8. Validation

`lint.js` enforces, deterministically, against the graph:

- **E1** every node (except `.claude/` tooling) has frontmatter with a
  non-empty `type`, matching its label;
- **E2** every relative markdown link in every body resolves to a node;
- **E3** every concept/entity/source node has non-empty `title` and
  `description` (what index generation needs);
- **E4** `sources/<slug>` ↔ `raw/<slug>` parity (both directions);
- **W1** orphan concept/entity nodes (no inbound edge).

Semantic checks (contradictions, staleness, missing concepts) are an LLM pass,
not the script.
