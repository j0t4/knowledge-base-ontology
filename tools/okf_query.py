#!/usr/bin/env python
"""
okf_query — ejecuta consultas SPARQL sobre un bundle proyectado.

    python okf_query.py ../examples/research-bundle ../queries/01-confianza.rq
    python okf_query.py ../examples/research-bundle --all

Carga las ontologías junto a los datos porque varias consultas recorren la
jerarquía de propiedades (`?p rdfs:subPropertyOf* kbw:topicallyRelatedTo`), que
vive en el TBox y no en la proyección del bundle.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from rdflib import Graph

ROOT = Path(__file__).resolve().parent.parent

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")


def build_graph(target: Path, ontology: list[Path], base: str | None) -> Graph:
    graph = Graph()
    for path in ontology:
        graph.parse(path, format="turtle")
    if target.is_dir():
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from okf_lift import Lifter, OntologyMap, load_ontologies

        lifter = Lifter(target, OntologyMap(load_ontologies(ontology)), base)
        graph += lifter.run()
    else:
        graph.parse(target, format="turtle")
    return graph


def cell(value) -> str:
    """Literal(0) es falsy, así que un `or ""` borraría los ceros de un COUNT."""
    return "" if value is None else str(value)


def run(graph: Graph, query_file: Path) -> int:
    text = query_file.read_text(encoding="utf-8")
    header = [line[1:].strip() for line in text.split("\n") if line.startswith("#")]
    print(f"\n{'=' * 78}\n{query_file.name}")
    if header:
        print(f"  {header[0]}")
    print("=" * 78)

    try:
        rows = list(graph.query(text))
    except Exception as exc:                       # una consulta rota no tumba el resto
        print(f"  ERROR: {type(exc).__name__}: {exc}")
        return -1
    if not rows:
        print("  (sin resultados)")
        return 0
    names = [str(v) for v in rows[0].labels] if hasattr(rows[0], "labels") else []
    widths = [max(len(n), *(len(cell(r[i])) for r in rows)) for i, n in enumerate(names)]
    widths = [min(w, 46) for w in widths]

    print("  " + " | ".join(n[:w].ljust(w) for n, w in zip(names, widths)))
    print("  " + "-+-".join("-" * w for w in widths))
    for row in rows:
        cells = []
        for i, w in enumerate(widths):
            value = cell(row[i])
            cells.append((value[: w - 1] + "…" if len(value) > w else value).ljust(w))
        print("  " + " | ".join(cells))
    print(f"  ({len(rows)} filas)")
    return len(rows)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Ejecuta consultas SPARQL sobre un bundle OKF.")
    parser.add_argument("target", type=Path, help="directorio del bundle o .ttl proyectado")
    parser.add_argument("query", type=Path, nargs="*", help="ficheros .rq a ejecutar")
    parser.add_argument("--all", action="store_true", help="ejecuta todas las de ../queries/")
    parser.add_argument("--ontology", type=Path, nargs="*", default=None)
    parser.add_argument("--base")
    args = parser.parse_args(argv)

    ontology = [Path(p) for p in (args.ontology or sorted((ROOT / "ontology").glob("*.ttl")))]
    queries = [Path(q) for q in args.query]
    if args.all or not queries:
        queries = sorted((ROOT / "queries").glob("*.rq"))

    graph = build_graph(args.target, ontology, args.base)
    print(f"{len(graph)} triples cargados (datos + ontologías).")
    for query_file in queries:
        run(graph, query_file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
