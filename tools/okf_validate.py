#!/usr/bin/env python
"""
okf_validate — valida un bundle OKF contra los shapes SHACL.

    python okf_validate.py ../examples/research-bundle
    python okf_validate.py grafo.ttl --shapes ../shapes/okf-conformance.ttl

Acepta un directorio (lo proyecta a RDF sobre la marcha con okf_lift) o un
fichero Turtle ya proyectado.

Las ontologías se cargan como grafo de ontología, no como datos: SHACL resuelve
`sh:targetClass` siguiendo `rdfs:subClassOf*`, así que sin ellas una página de un
perfil de dominio (kbr:MethodPage) no sería alcanzada por los shapes escritos
contra la clase genérica (kbw:ConceptPage).

El código de salida es 1 solo si hay violaciones. Los avisos informan de la salud
de la wiki; no invalidan el bundle, y por eso no rompen una tubería.
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Namespace, URIRef
from rdflib.namespace import RDF

if hasattr(sys.stdout, "reconfigure"):        # consolas Windows en cp1252
    sys.stdout.reconfigure(errors="replace")
    sys.stderr.reconfigure(errors="replace")

SH = Namespace("http://www.w3.org/ns/shacl#")
ROOT = Path(__file__).resolve().parent.parent

SEVERITY_ORDER = ["Violation", "Warning", "Info"]
SEVERITY_LABEL = {
    "Violation": "VIOLACIONES  (rompen la conformidad OKF)",
    "Warning": "AVISOS       (el bundle se consume, con menos garantías)",
    "Info": "INFORMATIVO  (señales de salud, no defectos)",
}


def load_all(paths: list[Path]) -> Graph:
    graph = Graph()
    for path in paths:
        graph.parse(path, format="turtle")
    return graph


def build_data_graph(target: Path, ontology: list[Path], base: str | None) -> Graph:
    if target.is_dir():
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from okf_lift import Lifter, OntologyMap, load_ontologies

        lifter = Lifter(target, OntologyMap(load_ontologies(ontology)), base)
        graph = lifter.run()
        for warning in lifter.warnings:
            print(f"  lifter: {warning}", file=sys.stderr)
        return graph
    graph = Graph()
    graph.parse(target, format="turtle")
    return graph


def shape_name(shapes: Graph, node) -> str:
    """Nombre legible del shape. Los shapes de propiedad son anónimos, así que
    se sube al shape con nombre que los contiene."""
    if node is None:
        return "?"
    if isinstance(node, URIRef):
        return str(node).rsplit("#", 1)[-1] if "#" in str(node) else str(node)
    for parent in shapes.subjects(SH.property, node):
        return shape_name(shapes, parent)
    for parent in shapes.subjects(SH.sparql, node):
        return shape_name(shapes, parent)
    return str(node)


def report(results: Graph, shapes: Graph) -> dict[str, list[tuple[str, str, str]]]:
    grouped: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for node in results.subjects(RDF.type, SH.ValidationResult):
        severity = str(results.value(node, SH.resultSeverity) or "").rsplit("#", 1)[-1]
        focus = str(results.value(node, SH.focusNode) or "")
        message = str(results.value(node, SH.resultMessage) or "")
        source = shape_name(shapes, results.value(node, SH.sourceShape))
        grouped[severity].append((focus, message, source))
    return grouped


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Valida un bundle OKF contra los shapes SHACL.")
    parser.add_argument("target", type=Path, help="directorio del bundle o fichero .ttl ya proyectado")
    parser.add_argument("--shapes", type=Path, nargs="*", default=None,
                        help="ficheros de shapes (por defecto: ../shapes/*.ttl)")
    parser.add_argument("--ontology", type=Path, nargs="*", default=None,
                        help="ficheros de ontología (por defecto: ../ontology/*.ttl)")
    parser.add_argument("--base", help="IRI base del bundle")
    parser.add_argument("--strict", action="store_true", help="sale con código 1 también si hay avisos")
    args = parser.parse_args(argv)

    ontology = [Path(p) for p in (args.ontology or sorted((ROOT / "ontology").glob("*.ttl")))]
    shapes = [Path(p) for p in (args.shapes or sorted((ROOT / "shapes").glob("*.ttl")))]
    if not shapes:
        print("error: no se encontró ningún fichero de shapes", file=sys.stderr)
        return 2

    data = build_data_graph(args.target, ontology, args.base)
    shape_graph = load_all(shapes)
    _, results, _ = validate(
        data_graph=data,
        shacl_graph=shape_graph,
        ont_graph=load_all(ontology),
        advanced=True,
        inplace=False,
        allow_warnings=True,
    )

    grouped = report(results, shape_graph)
    total = sum(len(v) for v in grouped.values())
    print(f"\n{len(data)} triples validados contra {len(shapes)} ficheros de shapes.")
    if total == 0:
        print("Sin hallazgos.")
        return 0

    for severity in SEVERITY_ORDER:
        entries = grouped.get(severity)
        if not entries:
            continue
        print(f"\n--- {SEVERITY_LABEL[severity]} --- {len(entries)}")
        for focus, message, source in sorted(entries):
            print(f"  * {focus}")
            print(f"      {message}  [{source}]")
    for severity in grouped:
        if severity not in SEVERITY_ORDER:
            for focus, message, source in grouped[severity]:
                print(f"  * [{severity}] {focus}: {message}  [{source}]")

    violations = len(grouped.get("Violation", []))
    warnings = len(grouped.get("Warning", []))
    print()
    if violations:
        return 1
    if args.strict and warnings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
