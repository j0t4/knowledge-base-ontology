---
type: Attested Computation
title: "Recall@10 sobre MTEB"
description: "La manera sancionada de calcular la métrica de recuperación que citan estas páginas."
tags: [evaluacion, metrica]
status: stable
runtime: python
parameters:
  - { name: split, type: string, required: true }
  - { name: model_id, type: string, required: true }
executor:
  resource: ../references/skills/run-eval.md
  receipt: [run_id, executed_code, result]
attester:
  resource: ../references/attesters/recall.py
generated: { by: reference_agent/opus-5, at: 2026-08-03T08:00:00Z }
verified: { by: human:jota, at: 2026-08-05T10:00:00Z }
stale_after: 2027-01-31
sources:
  - id: protocolo
    resource: https://ejemplo.org/benchmarks/mteb/protocolo
    title: "Protocolo de evaluación de MTEB"
    author: team:mteb-maintainers
    last_modified: 2026-02-14
---

# Computation

```python
def recall_at_10(split: str, model_id: str) -> float:
    hits = load_runs(split=split, model=model_id)
    return sum(1 for h in hits if h.rank <= 10) / len(hits)
```

La computación solo liga los parámetros declarados, según el protocolo de
evaluación del banco de pruebas.[^protocolo]

Que esto sea un concepto aparte, y no un apartado dentro de la página del método,
es deliberado: la confianza se predica de la computación concreta. Recall y
precisión caducan y se verifican por separado, y cada una se atesta en su propia
ejecución.

# Related

- [MTEB](../entities/mteb.md) - el banco de pruebas sobre el que se calcula.
- [Recuperación aumentada por generación](../concepts/retrieval-augmented-generation.md) - la página que cita el valor.

[^protocolo]: Protocolo de evaluación de MTEB
