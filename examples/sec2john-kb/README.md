---
type: overview
title: "sec2john KB - Neo4j Edition"
description: "An Open Knowledge Format (OKF) knowledge base synthesized from the @sec2john YouTube channel (Linux, bash, hacking/CTF), stored in Neo4j."
tags: [readme, overview, neo4j, graph]
updated: 2026-08-08
---

# sec2john KB — Neo4j Edition

A synthesized, densely cross-linked knowledge base about Linux, bash, and
ethical hacking (CTF walkthroughs, living-off-the-land, system internals), in
[Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog)
(OKF v0.1) — **stored in Neo4j**. Every page is a node, every cross-link a typed
edge; the markdown tree (`concepts/`, `entities/`, `sources/`, `raw/`) is the
interchange format produced and consumed by `scripts/`.

Source: the full back catalog of [@sec2john](https://www.youtube.com/@sec2john)
(129 long-form videos, mostly Spanish-language). Transcripts are immutable
(`raw/`); summaries, concepts and entities are synthesized on top.

## What's inside

- **`concepts/`** — ideas, techniques, patterns; one page per durable idea, synthesizing every video that discusses it.
- **`entities/`** — tools, people, organizations.
- **`sources/`** — one summary page per video, with provenance to the raw transcript.
- **`raw/`** — immutable, timestamped transcripts (source of truth, 129 videos).
- **`scripts/`** — pipeline tooling: extraction validation (`validate_extractions.py`), canonicalization (`canonicalize.js` → `scripts/manifest.json` + `taxonomy.json`), page writing (`write_pages.js`), and Neo4j tooling (`neo4j.bat`, `import.js`, `export.js`, `lint.js`, `query.js`).
- **`index.md`** — start here (after `SCHEMA.md`).

## Quick start (Windows, portable Neo4j, no admin)

The portable Neo4j is shared with the sibling bundle `../open-kb-neo4j/` (the
graph is derived, re-importable from any bundle — see SCHEMA §7).

```bat
scripts\neo4j.bat start      rem arranca Neo4j local (log: ../open-kb-neo4j/neo4j/console.log)
npm install
node scripts\import.js       rem carga el bundle markdown en el grafo (idempotente)
node scripts\lint.js         rem chequeos de salud del grafo
node scripts\query.js "chroot"      rem consulta
node scripts\export.js       rem vuelca el grafo de vuelta a markdown (round-trip)
```
