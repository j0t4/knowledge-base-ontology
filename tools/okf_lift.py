#!/usr/bin/env python
"""
okf_lift — proyecta un bundle OKF de ficheros markdown a un grafo RDF.

Los .md son la fuente de verdad. Este grafo es una PROYECCIÓN regenerable:
nunca se edita a mano, se vuelve a generar.

    python okf_lift.py <bundle> -o grafo.ttl

El lifter no tiene cableado ningún tipo de dominio. Aprende qué clases,
propiedades, encabezados y claves de frontmatter existen leyendo las propias
ontologías, a través de estas anotaciones:

    okf:typeName        valor de `type` ............ clase de documento
    kbw:topicClass      clase de página ............ clase del tema que describe
    kbw:subtypeName     valor de `subtype` ......... clase de tema afinada
    kbw:sectionHeading  encabezado markdown ........ propiedad de la arista
    kbw:frontmatterKey  clave YAML ................. propiedad
    kbw:subjectLevel /  "document" | "topic" ....... a qué extremo se ancla
    kbw:objectLevel                                  cada lado de la arista

Añadir un perfil de dominio es añadir un .ttl, no tocar este fichero.

El grafo resultante no contiene NINGÚN nodo en blanco: todo recibe un IRI
determinista derivado de la ruta del fichero, de modo que dos ejecuciones
sobre el mismo bundle producen ficheros idénticos y el diff de un cambio en
el markdown es legible en el RDF.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote, urlparse

import yaml
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, FOAF, OWL, RDF, RDFS, SKOS, XSD

OKF = Namespace("https://w3id.org/okf/ns#")
KBW = Namespace("https://w3id.org/kbw/ns#")
PROV = Namespace("http://www.w3.org/ns/prov#")
DCAT = Namespace("http://www.w3.org/ns/dcat#")
ACTOR = Namespace("https://w3id.org/okf/actor/")

RESERVED = {"index.md", "log.md"}
DEFAULT_BASE = "https://example.org/kb/"

# Claves de frontmatter que el núcleo OKF trata de forma especial y que, por
# tanto, no deben caer en el cajón de campos no reconocidos.
CORE_KEYS = {
    "type", "title", "description", "resource", "tags", "sources", "usage_window",
    "generated", "verified", "status", "stale_after", "runtime", "parameters",
    "computation", "executor", "attester", "okf_version", "base_iri",
    "created", "updated", "timestamp", "subtype", "id", "slug",
}


# --------------------------------------------------------------------------
# utilidades
# --------------------------------------------------------------------------

def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", str(text)).encode("ascii", "ignore").decode()
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[\s_]+", "-", text) or "x"


def norm_heading(text: str) -> str:
    """Normaliza un encabezado para emparejarlo con kbw:sectionHeading."""
    text = re.sub(r"[`*_]", "", text).strip().rstrip(":").strip()
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", text).lower()


def is_external(target: str) -> bool:
    return bool(urlparse(target).scheme) or target.startswith("//")


LINK_MARKUP_RE = re.compile(r"(?<!!)\[([^\]]*)\]\([^)\s]+(?:\s+\"[^\"]*\")?\)")


def plain_text(markdown: str) -> str:
    """Prosa sin sintaxis de enlace: `[texto](destino)` se queda en `texto`.

    Los destinos ya viajan como aristas del grafo; conservarlos también dentro
    del literal solo estorbaría a quien lo lea."""
    return LINK_MARKUP_RE.sub(r"\1", markdown).strip()


def typed_date(value) -> Literal:
    if isinstance(value, dt.datetime):
        return Literal(value.isoformat(), datatype=XSD.dateTime)
    if isinstance(value, dt.date):
        return Literal(value.isoformat(), datatype=XSD.date)
    text = str(value).strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return Literal(text, datatype=XSD.date)
    return Literal(text, datatype=XSD.dateTime)


def split_frontmatter(raw: str):
    """Devuelve (frontmatter_dict, cuerpo). Sin frontmatter -> ({}, texto)."""
    if not raw.startswith("---"):
        return {}, raw
    parts = raw.split("\n")
    if parts[0].strip() != "---":
        return {}, raw
    for i in range(1, len(parts)):
        if parts[i].strip() == "---":
            block = "\n".join(parts[1:i])
            body = "\n".join(parts[i + 1:])
            try:
                data = yaml.safe_load(block) or {}
            except yaml.YAMLError as exc:
                raise ValueError(f"frontmatter YAML inválido: {exc}") from exc
            if not isinstance(data, dict):
                raise ValueError("el frontmatter debe ser un mapa YAML")
            return data, body
    return {}, raw


def as_list(value):
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


# --------------------------------------------------------------------------
# el mapa que el lifter aprende de las ontologías
# --------------------------------------------------------------------------

class OntologyMap:
    """Lee las anotaciones de mapeo y calcula la jerarquía de clases."""

    def __init__(self, graph: Graph):
        self.g = graph
        self.type_map: dict[str, URIRef] = {}
        self.subtype_map: dict[str, URIRef] = {}
        self.topic_class: dict[URIRef, URIRef] = {}
        self.heading_map: dict[str, list[URIRef]] = {}
        self.fm_map: dict[str, list[URIRef]] = {}
        self.ancestors: dict[URIRef, set[URIRef]] = {}

        for cls, name in graph.subject_objects(OKF.typeName):
            self.type_map[str(name).strip().lower()] = cls
        for cls, name in graph.subject_objects(KBW.subtypeName):
            self.subtype_map[str(name).strip().lower()] = cls
        for cls, topic in graph.subject_objects(KBW.topicClass):
            self.topic_class[cls] = topic
        for prop, heading in graph.subject_objects(KBW.sectionHeading):
            self.heading_map.setdefault(norm_heading(str(heading)), []).append(prop)
        for prop, key in graph.subject_objects(KBW.frontmatterKey):
            self.fm_map.setdefault(str(key).strip(), []).append(prop)

        for cls in set(graph.subjects(RDF.type, OWL.Class)):
            if isinstance(cls, URIRef):
                self.ancestors[cls] = self._closure(cls)

    def _closure(self, cls: URIRef) -> set[URIRef]:
        seen, stack = {cls}, [cls]
        while stack:
            cur = stack.pop()
            for parent in self.g.objects(cur, RDFS.subClassOf):
                if isinstance(parent, URIRef) and parent not in seen:
                    seen.add(parent)
                    stack.append(parent)
        return seen

    def is_a(self, cls: URIRef, ancestor: URIRef) -> bool:
        return ancestor in self.ancestors.get(cls, {cls})

    def topic_class_for(self, page_class: URIRef) -> URIRef | None:
        """Clase de tema declarada por la página o heredada de sus ancestros."""
        for cls in [page_class] + list(self.ancestors.get(page_class, set())):
            if cls in self.topic_class:
                return self.topic_class[cls]
        return None

    def is_datatype_property(self, prop: URIRef) -> bool:
        return (prop, RDF.type, OWL.DatatypeProperty) in self.g

    def domain_of(self, prop: URIRef):
        return [o for o in self.g.objects(prop, RDFS.domain) if isinstance(o, URIRef)]

    def range_of(self, prop: URIRef):
        return [o for o in self.g.objects(prop, RDFS.range) if isinstance(o, URIRef)]

    def level(self, prop: URIRef, which: str) -> str:
        key = KBW.subjectLevel if which == "subject" else KBW.objectLevel
        value = self.g.value(prop, key)
        return str(value) if value else "topic"


# --------------------------------------------------------------------------
# el bundle
# --------------------------------------------------------------------------

class Doc:
    """Un fichero markdown del bundle, ya parseado."""

    __slots__ = ("path", "rel", "cid", "fm", "body", "iri", "topic", "classes", "reserved")

    def __init__(self, path: Path, rel: str, fm: dict, body: str):
        self.path = path
        self.rel = rel                       # ruta relativa posix, con .md
        self.cid = rel[:-3] if rel.endswith(".md") else rel
        self.fm = fm
        self.body = body
        self.iri: URIRef | None = None
        self.topic: URIRef | None = None
        self.classes: set[URIRef] = set()
        self.reserved = Path(rel).name in RESERVED


class Lifter:
    def __init__(self, bundle: Path, onto: OntologyMap, base: str | None,
                 materialize: bool = False):
        self.bundle = bundle
        self.onto = onto
        self.materialize = materialize
        self.g = Graph()
        self.warnings: list[str] = []
        self.docs: dict[str, Doc] = {}       # cid -> Doc
        self.by_rel: dict[str, Doc] = {}     # ruta relativa -> Doc
        self.base = base
        self._read_files()
        if self.base is None:
            self.base = self._discover_base()
        self.B = Namespace(self.base)
        self.bundle_iri = URIRef(self.base)

    # -- lectura -----------------------------------------------------------

    def _read_files(self):
        for path in sorted(self.bundle.rglob("*.md")):
            rel = path.relative_to(self.bundle).as_posix()
            try:
                fm, body = split_frontmatter(path.read_text(encoding="utf-8"))
            except ValueError as exc:
                self.warn(f"{rel}: {exc}")
                fm, body = {}, ""
            doc = Doc(path, rel, fm, body)
            self.docs[doc.cid] = doc
            self.by_rel[rel] = doc

    def _discover_base(self) -> str:
        root = self.by_rel.get("index.md")
        if root and root.fm.get("base_iri"):
            base = str(root.fm["base_iri"])
            return base if base.endswith(("/", "#")) else base + "/"
        return f"{DEFAULT_BASE}{slugify(self.bundle.resolve().name)}/"

    def warn(self, message: str):
        self.warnings.append(message)

    # -- IRIs --------------------------------------------------------------

    def doc_iri(self, doc: Doc) -> URIRef:
        return URIRef(self.base + quote(doc.cid, safe="/-._~"))

    def dir_iri(self, rel_dir: str) -> URIRef:
        if rel_dir in ("", "."):
            return self.bundle_iri
        return URIRef(self.base + quote(rel_dir.strip("/"), safe="/-._~") + "/")

    def actor_iri(self, text: str) -> tuple[URIRef, URIRef]:
        text = str(text).strip()
        if text.startswith("human:"):
            return ACTOR[f"human/{quote(text[6:], safe='')}"], OKF.HumanActor
        if text.startswith("process:"):
            return ACTOR[f"process/{quote(text[8:], safe='')}"], OKF.ProcessActor
        if text.startswith(("team:", "org:")):
            tail = text.split(":", 1)[1]
            return ACTOR[f"team/{quote(tail, safe='')}"], OKF.TeamActor
        if "/" in text:
            return ACTOR[f"agent/{quote(text, safe='/')}"], OKF.SoftwareActor
        return ACTOR[f"other/{quote(text, safe='')}"], OKF.Actor

    def normalize_rel(self, doc: Doc, target: str) -> str:
        """Ruta del bundle a la que apunta un enlace, con los `..` resueltos.

        Un enlace que empieza por `/` es relativo a la raíz del bundle (la forma
        recomendada, porque sobrevive a mover el documento dentro de su
        subdirectorio); cualquier otra es relativa al documento."""
        if target.startswith("/"):
            candidate = target.lstrip("/")
        else:
            candidate = (Path(doc.rel).parent / target).as_posix()
        parts: list[str] = []
        for part in candidate.split("/"):
            if part in ("", "."):
                continue
            if part == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(part)
        return "/".join(parts) + ("/" if target.endswith("/") else "")

    def resolve_link(self, doc: Doc, target: str) -> Doc | None:
        """Resuelve un enlace markdown a un documento del bundle, o None."""
        target = target.split("#")[0].split("?")[0].strip()
        if not target or is_external(target):
            return None
        rel = self.normalize_rel(doc, target)
        if rel in self.by_rel:
            return self.by_rel[rel]
        if rel.endswith("/") and (rel + "index.md") in self.by_rel:
            return self.by_rel[rel + "index.md"]
        if (rel + ".md") in self.by_rel:
            return self.by_rel[rel + ".md"]
        return None

    # -- pasada 1: identidad y tipos --------------------------------------

    def pass_types(self):
        g = self.g
        g.add((self.bundle_iri, RDF.type, OKF.Bundle))
        g.add((self.bundle_iri, DCTERMS.title, Literal(self.bundle.resolve().name)))

        dirs = set()
        for doc in self.docs.values():
            doc.iri = self.doc_iri(doc)
            g.add((doc.iri, OKF.conceptId, Literal(doc.cid)))
            g.add((doc.iri, OKF.filePath, Literal(doc.rel)))
            g.add((doc.iri, OKF.inBundle, self.bundle_iri))
            g.add((self.bundle_iri, OKF.hasDocument, doc.iri))

            parent = Path(doc.rel).parent.as_posix()
            parent = "" if parent == "." else parent
            g.add((doc.iri, OKF.inDirectory, self.dir_iri(parent)))
            dirs.add(parent)

            name = Path(doc.rel).name
            if name == "index.md":
                self._add_class(doc, OKF.IndexDocument)
                if doc.rel == "index.md" and doc.fm.get("okf_version"):
                    g.add((self.bundle_iri, OKF.okfVersion, Literal(str(doc.fm["okf_version"]))))
            elif name == "log.md":
                self._add_class(doc, OKF.LogDocument)
            else:
                self._type_concept_doc(doc)

        for rel_dir in dirs:
            iri = self.dir_iri(rel_dir)
            if iri != self.bundle_iri:
                g.add((iri, RDF.type, OKF.Directory))
                up = Path(rel_dir).parent.as_posix()
                up = "" if up == "." else up
                g.add((self.dir_iri(up), OKF.hasSubdirectory, iri))

    def _add_class(self, doc: Doc, cls: URIRef):
        doc.classes.add(cls)
        self.g.add((doc.iri, RDF.type, cls))

    def _type_concept_doc(self, doc: Doc):
        raw_type = doc.fm.get("type")
        if raw_type is None:
            self.warn(f"{doc.rel}: falta `type` (único campo obligatorio de OKF)")
            self._add_class(doc, OKF.ConceptDocument)
            return
        self.g.add((doc.iri, OKF.frontmatterType, Literal(str(raw_type))))
        cls = self.onto.type_map.get(str(raw_type).strip().lower())
        if cls is None:
            # Un `type` desconocido no es un error: los consumidores deben
            # tolerarlo tratándolo como concepto genérico.
            self._add_class(doc, OKF.ConceptDocument)
            return
        self._add_class(doc, cls)
        for ancestor in self.onto.ancestors.get(cls, set()):
            doc.classes.add(ancestor)

        topic_cls = self.onto.topic_class_for(cls)
        if topic_cls is None:
            return
        subtype = doc.fm.get("subtype")
        if subtype and str(subtype).strip().lower() in self.onto.subtype_map:
            candidate = self.onto.subtype_map[str(subtype).strip().lower()]
            if self.onto.is_a(candidate, topic_cls):
                topic_cls = candidate
            else:
                self.warn(f"{doc.rel}: subtype '{subtype}' no es un subtipo de "
                          f"{topic_cls.split('#')[-1]}")
                topic_cls = candidate
        elif subtype:
            self.warn(f"{doc.rel}: subtype '{subtype}' desconocido en las ontologías cargadas")

        # Identidad del tema: si hay `resource`, ESE URI es la cosa descrita.
        resource = doc.fm.get("resource")
        if resource and is_external(str(resource)):
            doc.topic = URIRef(str(resource).strip())
        else:
            doc.topic = URIRef(str(doc.iri) + "#topic")
        self.g.add((doc.topic, RDF.type, topic_cls))
        doc.classes.add(topic_cls)
        self.g.add((doc.iri, FOAF.primaryTopic, doc.topic))
        self.g.add((doc.topic, KBW.describedByPage, doc.iri))

    def classes_of(self, node: URIRef) -> set[URIRef]:
        out = set()
        for cls in self.g.objects(node, RDF.type):
            if isinstance(cls, URIRef):
                out |= self.onto.ancestors.get(cls, {cls})
        return out

    # -- pasada 2: frontmatter --------------------------------------------

    def pass_frontmatter(self):
        for doc in self.docs.values():
            # Los ficheros reservados no son documentos de concepto: no llevan
            # frontmatter (salvo el `okf_version` del index.md raíz, ya leído),
            # así que darles confianza o ciclo de vida sería inventárselos.
            if doc.reserved:
                continue
            self._lift_frontmatter(doc)

    def _lift_frontmatter(self, doc: Doc):
        g, fm, s = self.g, doc.fm, doc.iri
        subject_topic = doc.topic or doc.iri

        if fm.get("title"):
            g.add((s, DCTERMS.title, Literal(str(fm["title"]))))
            if doc.topic is not None:
                label = Literal(str(fm["title"]))
                g.add((doc.topic, RDFS.label, label))
                g.add((doc.topic, SKOS.prefLabel, label))
        if fm.get("description"):
            g.add((s, DCTERMS.description, Literal(str(fm["description"]))))
            if doc.topic is not None:
                g.add((doc.topic, SKOS.definition, Literal(str(fm["description"]))))
        if fm.get("resource"):
            g.add((s, OKF.describes, URIRef(str(fm["resource"]).strip())))
        for tag in as_list(fm.get("tags")):
            g.add((s, DCAT.keyword, Literal(str(tag))))
            tag_iri = URIRef(self.base + "tags/" + quote(slugify(tag), safe=""))
            g.add((s, OKF.hasTag, tag_iri))
            g.add((tag_iri, RDF.type, SKOS.Concept))
            g.add((tag_iri, SKOS.prefLabel, Literal(str(tag))))
            g.add((tag_iri, SKOS.inScheme, URIRef(self.base + "tags/")))
            g.add((URIRef(self.base + "tags/"), RDF.type, SKOS.ConceptScheme))

        # --- fechas del documento
        if fm.get("created"):
            g.add((s, DCTERMS.created, typed_date(fm["created"])))
        if fm.get("updated"):
            g.add((s, DCTERMS.modified, typed_date(fm["updated"])))

        # --- confianza
        generated = fm.get("generated")
        if isinstance(generated, dict):
            if generated.get("by"):
                g.add((s, OKF.generatedBy, self._actor(generated["by"])))
            if generated.get("at"):
                g.add((s, OKF.generatedAt, typed_date(generated["at"])))
        elif fm.get("timestamp"):
            # OKF v0.1: `timestamp` queda superado por generated.at, pero un
            # consumidor v0.2 PUEDE recurrir a él cuando `generated` no está.
            g.add((s, OKF.generatedAt, typed_date(fm["timestamp"])))

        verifications = fm.get("verified")
        if isinstance(verifications, dict):
            verifications = [verifications]      # un mapa suelto es una lista de uno
        human, machine = False, False
        for i, entry in enumerate(as_list(verifications)):
            if not isinstance(entry, dict):
                continue
            node = URIRef(f"{s}#verified-{i}")
            g.add((s, OKF.wasVerifiedBy, node))
            g.add((node, RDF.type, OKF.Verification))
            if entry.get("by"):
                actor = self._actor(entry["by"])
                g.add((node, PROV.wasAssociatedWith, actor))
                g.add((s, OKF.verifiedByActor, actor))
                if (actor, RDF.type, OKF.HumanActor) in g:
                    human = True
                else:
                    machine = True
            if entry.get("at"):
                g.add((node, PROV.endedAtTime, typed_date(entry["at"])))
        tier = OKF.HumanReviewed if human else (OKF.MachineConfirmed if machine else OKF.Unverified)
        g.add((s, OKF.trustTier, tier))

        # --- ciclo de vida
        status = str(fm.get("status", "stable")).strip().lower()
        g.add((s, OKF.status, {"draft": OKF.Draft, "deprecated": OKF.Deprecated}.get(status, OKF.Stable)))
        if status not in ("draft", "stable", "deprecated"):
            self.warn(f"{doc.rel}: status '{status}' fuera de draft|stable|deprecated")
        if fm.get("stale_after"):
            g.add((s, OKF.staleAfter, typed_date(fm["stale_after"])))

        self._lift_sources(doc)
        self._lift_computation(doc)
        self._lift_mapped_keys(doc, subject_topic)
        self._lift_extra_keys(doc)

    def _actor(self, text) -> URIRef:
        iri, cls = self.actor_iri(text)
        self.g.add((iri, RDF.type, cls))
        self.g.add((iri, OKF.actorString, Literal(str(text).strip())))
        self.g.add((iri, RDFS.label, Literal(str(text).split(":")[-1].strip())))
        return iri

    def _lift_sources(self, doc: Doc):
        g, s = self.g, doc.iri
        shared_window = doc.fm.get("usage_window")
        for i, entry in enumerate(as_list(doc.fm.get("sources"))):
            if not isinstance(entry, dict):
                continue
            sid = str(entry.get("id") or i)
            ref = URIRef(f"{s}#source-{quote(slugify(sid), safe='')}")
            g.add((s, OKF.hasSourceReference, ref))
            g.add((ref, RDF.type, OKF.SourceReference))
            if entry.get("id"):
                g.add((ref, OKF.sourceId, Literal(str(entry["id"]))))

            resource = entry.get("resource")
            if resource is None:
                self.warn(f"{doc.rel}: entrada de `sources` sin `resource` (obligatorio)")
                continue
            target = self._source_entity(doc, ref, str(resource))
            g.add((ref, PROV.entity, target))
            g.add((s, OKF.derivedFromSource, target))
            if entry.get("title"):
                g.add((target, DCTERMS.title, Literal(str(entry["title"]))))
            if entry.get("author"):
                g.add((target, OKF.sourceAuthor, self._actor(entry["author"])))
            if entry.get("last_modified"):
                g.add((target, DCTERMS.modified, typed_date(entry["last_modified"])))

            if entry.get("usage_count") is not None:
                g.add((ref, OKF.usageCount, Literal(int(entry["usage_count"]))))
            # La ventana compartida enmarca RECUENTOS: colgarla de una entrada
            # que no tiene ninguno solo añadiría ruido.
            window = entry.get("usage_window")
            if window is None and entry.get("usage_count") is not None:
                window = shared_window
            if isinstance(window, dict):
                win = URIRef(f"{ref}-window")
                g.add((ref, OKF.usageWindow, win))
                g.add((win, RDF.type, OKF.UsageWindow))
                if window.get("from"):
                    g.add((win, OKF.windowFrom, typed_date(window["from"])))
                if window.get("to"):
                    g.add((win, OKF.windowTo, typed_date(window["to"])))

    def _source_entity(self, doc: Doc, ref: URIRef, resource: str) -> URIRef:
        """Una fuente es un artefacto seguible o un descriptor de ámbito."""
        resource = resource.strip()
        if is_external(resource):
            iri = URIRef(resource)
            self.g.add((iri, RDF.type, OKF.Source))
            return iri
        target = self.resolve_link(doc, resource)
        if target is not None:
            self.g.add((target.iri, RDF.type, OKF.Source))
            return target.iri
        if "/" in resource or resource.endswith(".md"):
            # ruta que no resuelve: se conserva como fuente externa al bundle
            iri = URIRef(self.base + quote(resource.lstrip("/"), safe="/-._~"))
            self.g.add((iri, RDF.type, OKF.Source))
            return iri
        iri = URIRef(self.base + "scope/" + quote(slugify(resource), safe=""))
        self.g.add((iri, RDF.type, OKF.ScopeDescriptor))
        self.g.add((iri, OKF.sourceScope, Literal(resource)))
        return iri

    def _lift_computation(self, doc: Doc):
        g, fm, s = self.g, doc.fm, doc.iri
        if not any(k in fm for k in ("runtime", "parameters", "executor", "attester", "computation")):
            return
        if OKF.AttestedComputation not in doc.classes:
            self.warn(f"{doc.rel}: usa campos de computación pero su `type` no es Attested Computation")
        if fm.get("runtime"):
            g.add((s, OKF.runtimeName, Literal(str(fm["runtime"]))))
        for i, param in enumerate(as_list(fm.get("parameters"))):
            if not isinstance(param, dict):
                continue
            node = URIRef(f"{s}#param-{quote(slugify(param.get('name', i)), safe='')}")
            g.add((s, OKF.hasParameter, node))
            g.add((node, RDF.type, OKF.Parameter))
            g.add((node, OKF.position, Literal(i, datatype=XSD.integer)))
            if param.get("name"):
                g.add((node, OKF.parameterName, Literal(str(param["name"]))))
            if param.get("type"):
                g.add((node, OKF.parameterType, Literal(str(param["type"]))))
            if param.get("required") is not None:
                g.add((node, OKF.required, Literal(bool(param["required"]))))
        if fm.get("computation"):
            g.add((s, OKF.computationResource, self._path_ref(doc, str(fm["computation"]))))
        executor = fm.get("executor")
        if isinstance(executor, dict):
            node = URIRef(f"{s}#executor")
            g.add((s, OKF.hasExecutor, node))
            g.add((node, RDF.type, OKF.Executor))
            if executor.get("resource"):
                g.add((node, OKF.executorResource, self._path_ref(doc, str(executor["resource"]))))
            for field in as_list(executor.get("receipt")):
                g.add((node, OKF.receiptField, Literal(str(field))))
        attester = fm.get("attester")
        if isinstance(attester, dict):
            node = URIRef(f"{s}#attester")
            g.add((s, OKF.hasAttester, node))
            g.add((node, RDF.type, OKF.Attester))
            if attester.get("resource"):
                g.add((node, OKF.attesterResource, self._path_ref(doc, str(attester["resource"]))))

    def _path_ref(self, doc: Doc, path: str) -> URIRef:
        """IRI de un campo con valor de ruta (`computation`, `executor.resource`…).

        Puede apuntar a algo que no es un documento markdown —un script, un
        contenedor—, así que si no resuelve a una página se acuña igualmente un
        IRI dentro del bundle en vez de descartarlo."""
        if is_external(path):
            return URIRef(path)
        target = self.resolve_link(doc, path)
        if target is not None:
            return target.iri
        return URIRef(self.base + quote(self.normalize_rel(doc, path), safe="/-._~"))

    def _lift_mapped_keys(self, doc: Doc, subject_topic: URIRef):
        """Claves declaradas por las ontologías mediante kbw:frontmatterKey."""
        for key, props in self.onto.fm_map.items():
            if key not in doc.fm:
                continue
            for value in as_list(doc.fm[key]):
                prop = self._pick_property(props, doc, "frontmatter")
                if prop is None:
                    continue
                subject = doc.iri if self.onto.level(prop, "subject") == "document" else subject_topic
                if self.onto.is_datatype_property(prop):
                    self.g.add((subject, prop, self._typed_literal(prop, value)))
                    continue
                target = self.resolve_link(doc, str(value))
                if target is not None:
                    obj = target.iri if self.onto.level(prop, "object") == "document" else (target.topic or target.iri)
                    self.g.add((subject, prop, obj))
                elif is_external(str(value)):
                    self.g.add((subject, prop, URIRef(str(value))))
                else:
                    self.warn(f"{doc.rel}: `{key}: {value}` no resuelve a ningún documento del bundle")

    def _typed_literal(self, prop: URIRef, value) -> Literal:
        ranges = self.onto.range_of(prop)
        if XSD.date in ranges or XSD.dateTime in ranges:
            return typed_date(value)
        if XSD.integer in ranges:
            return Literal(int(value), datatype=XSD.integer)
        if XSD.boolean in ranges:
            return Literal(bool(value))
        return Literal(str(value))

    def _lift_extra_keys(self, doc: Doc):
        """Preserva las claves que ninguna capa cargada sabe interpretar."""
        for key, value in doc.fm.items():
            if key in CORE_KEYS or key in self.onto.fm_map:
                continue
            node = URIRef(f"{doc.iri}#field-{quote(slugify(key), safe='')}")
            self.g.add((doc.iri, OKF.extraField, node))
            self.g.add((node, RDF.type, OKF.ExtraField))
            self.g.add((node, OKF.fieldName, Literal(str(key))))
            for item in as_list(value):
                self.g.add((node, OKF.fieldValue, Literal(str(item))))

    # -- pasada 3: cuerpo --------------------------------------------------

    LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
    FOOTNOTE_USE_RE = re.compile(r"(?<!^)\[\^([^\]]+)\]")
    HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*$")

    def pass_bodies(self):
        for doc in self.docs.values():
            name = Path(doc.rel).name
            if name == "index.md":
                self._lift_index(doc)
            elif name == "log.md":
                self._lift_log(doc)
            else:
                self._lift_body(doc)

    def _iter_lines(self, body: str):
        """Recorre el cuerpo saltando bloques de código y llevando el encabezado vivo."""
        heading, fence = "", None
        for line in body.split("\n"):
            stripped = line.strip()
            if fence:
                if stripped.startswith(fence):
                    fence = None
                continue
            if stripped.startswith("```") or stripped.startswith("~~~"):
                fence = stripped[:3]
                continue
            match = self.HEADING_RE.match(line)
            if match:
                heading = norm_heading(match.group(2))
                continue
            yield heading, line

    def _lift_body(self, doc: Doc):
        g = self.g
        subject_topic = doc.topic or doc.iri
        quote_index, contradiction_index = 0, 0
        blockquote: list[tuple[str, str]] = []

        def flush_quote():
            nonlocal blockquote, quote_index, contradiction_index
            if not blockquote:
                return
            text = " ".join(t for _, t in blockquote).strip()
            blockquote = []
            contradiction = re.match(r"^\*\*Contradicci[oó]n:?\*\*|^\*\*Contradiction:?\*\*", text, re.I)
            if contradiction:
                node = URIRef(f"{doc.iri}#contradiction-{contradiction_index}")
                contradiction_index += 1
                note = text[contradiction.end():].strip()
                g.add((doc.iri, KBW.hasContradiction, node))
                g.add((node, RDF.type, KBW.Contradiction))
                g.add((node, KBW.contradictionNote, Literal(plain_text(note))))
                if doc.topic is not None:
                    g.add((node, KBW.aboutTopic, doc.topic))
                for _, target in self.LINK_RE.findall(text):
                    ref = self.resolve_link(doc, target)
                    if ref is not None:
                        g.add((node, KBW.conflictingSource, ref.iri))
                return
            anchored = re.match(r"^\**\[([^\]]{1,60})\]\**\s*[:—-]?\s*(.+)$", text, re.S)
            if not anchored:
                return
            node = URIRef(f"{doc.iri}#quote-{quote_index}")
            quote_index += 1
            g.add((doc.iri, KBW.hasQuotation, node))
            g.add((node, RDF.type, KBW.Quotation))
            g.add((node, KBW.locator, Literal(anchored.group(1).strip())))
            g.add((node, KBW.quoteText, Literal(anchored.group(2).strip().strip('"“”'))))
            g.add((node, KBW.supportsClaim, doc.iri))

        self._lift_inline_computation(doc)

        for heading, line in self._iter_lines(doc.body):
            stripped = line.strip()
            if stripped.startswith(">"):
                blockquote.append((heading, stripped.lstrip("> ").strip()))
                continue
            flush_quote()

            if re.match(r"^\[\^[^\]]+\]:", stripped):
                continue                                # definición de nota al pie
            for label in self.FOOTNOTE_USE_RE.findall(line):
                g.add((doc.iri, OKF.citesSourceId, Literal(label)))

            for _, target in self.LINK_RE.findall(line):
                ref = self.resolve_link(doc, target)
                if ref is None:
                    if not is_external(target) and not target.startswith("#"):
                        g.add((doc.iri, OKF.unresolvedLinkTarget, Literal(target)))
                    continue
                g.add((doc.iri, OKF.linksTo, ref.iri))
                self._typed_edge(doc, subject_topic, heading, ref)
        flush_quote()

    def _lift_inline_computation(self, doc: Doc):
        """El bloque de código bajo `# Computation`, vallado o indentado.

        Solo cuenta si el frontmatter no apunta ya a un fichero: la especificación
        ofrece las dos vías como alternativas, no como complemento."""
        if OKF.AttestedComputation not in doc.classes or doc.fm.get("computation"):
            return
        lines, inside, fence = [], False, None
        for line in doc.body.split("\n"):
            stripped = line.strip()
            if fence is None:
                match = self.HEADING_RE.match(line)
                if match:
                    inside = norm_heading(match.group(2)) == "computation"
                    continue
            if not inside:
                continue
            if stripped.startswith(("```", "~~~")):
                fence = None if fence else stripped[:3]
                continue
            if fence is not None:
                lines.append(line)
            elif line.startswith("    "):
                lines.append(line[4:])
            elif line.startswith("\t"):
                lines.append(line[1:])
        text = "\n".join(lines).strip()
        if text:
            self.g.add((doc.iri, OKF.computationText, Literal(text)))

    def _typed_edge(self, doc: Doc, subject_topic: URIRef, heading: str, ref: Doc):
        props = self.onto.heading_map.get(heading)
        if not props:
            return
        prop = self._pick_property(props, doc, heading, ref)
        if prop is None:
            return
        subject = doc.iri if self.onto.level(prop, "subject") == "document" else subject_topic
        obj = ref.iri if self.onto.level(prop, "object") == "document" else (ref.topic or ref.iri)
        self.g.add((subject, prop, obj))
        self._skos_alignment(prop, subject, obj)

    def _skos_alignment(self, prop: URIRef, subject: URIRef, obj: URIRef):
        """Alineamiento SKOS oportunista: solo cuando ambos extremos son ideas.

        SKOS declara skos:Concept como dominio de skos:related y skos:broader,
        así que usar esas propiedades entre entidades del mundo (una herramienta,
        una persona) las convertiría en conceptos de tesauro. Se alinea, por
        tanto, únicamente donde es correcto."""
        both_ideas = (KBW.Idea in self.classes_of(subject) and KBW.Idea in self.classes_of(obj))
        if not both_ideas:
            return
        if prop == KBW.partOf:
            self.g.add((subject, SKOS.broaderTransitive, obj))
        elif prop == KBW.relatedTo:
            self.g.add((subject, SKOS.related, obj))

    def _pick_property(self, props: list[URIRef], doc: Doc, context: str, ref: Doc | None = None):
        """Elige, entre varias propiedades candidatas, la compatible con los tipos.

        Un mismo encabezado puede alimentar propiedades distintas según de qué
        página cuelgue: `## Tools` bajo una idea es kbw:implementedBy, y ese
        mismo encabezado bajo una entidad no lo es. El dominio y el rango
        declarados en la ontología deciden."""
        if len(props) == 1:
            return props[0]
        subject_classes = doc.classes | self.classes_of(doc.iri)
        if doc.topic is not None:
            subject_classes |= self.classes_of(doc.topic)
        object_classes: set[URIRef] = set()
        if ref is not None:
            object_classes = ref.classes | self.classes_of(ref.iri)
            if ref.topic is not None:
                object_classes |= self.classes_of(ref.topic)
        best = None
        for prop in props:
            domains = self.onto.domain_of(prop)
            ranges = self.onto.range_of(prop)
            if domains and not (set(domains) & subject_classes):
                continue
            if ranges and object_classes and not (set(ranges) & object_classes):
                continue
            best = prop
            break
        if best is None:
            self.warn(f"{doc.rel}: '{context}' no encaja con ninguna propiedad candidata "
                      f"({', '.join(p.split('#')[-1] for p in props)}); se omite")
        return best

    def _lift_index(self, doc: Doc):
        for heading, line in self._iter_lines(doc.body):
            for _, target in self.LINK_RE.findall(line):
                ref = self.resolve_link(doc, target)
                if ref is not None:
                    self.g.add((doc.iri, OKF.indexes, ref.iri))

    LOG_DATE_RE = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})\s*$")
    LOG_ITEM_RE = re.compile(r"^\s*[-*]\s+(?:\*\*(?P<kind>[^*]+?)\*\*\s*:?\s*)?(?P<text>.+)$")

    def _lift_log(self, doc: Doc):
        current_date, index = None, 0
        for line in doc.body.split("\n"):
            date_match = self.LOG_DATE_RE.match(line.strip())
            if date_match:
                current_date = date_match.group(1)
                continue
            item = self.LOG_ITEM_RE.match(line)
            if not item or current_date is None:
                continue
            node = URIRef(f"{doc.iri}#entry-{current_date}-{index}")
            index += 1
            self.g.add((doc.iri, OKF.hasLogEntry, node))
            self.g.add((node, RDF.type, OKF.LogEntry))
            self.g.add((node, DCTERMS.date, Literal(current_date, datatype=XSD.date)))
            if item.group("kind"):
                self.g.add((node, OKF.entryKind, Literal(item.group("kind").strip())))
            text = item.group("text").strip()
            self.g.add((node, RDFS.comment, Literal(plain_text(text))))
            for _, target in self.LINK_RE.findall(text):
                ref = self.resolve_link(doc, target)
                if ref is not None:
                    self.g.add((node, OKF.mentions, ref.iri))

    # -- capa (bruta / sintetizada / contrato) ----------------------------

    def pass_layers(self):
        for doc in self.docs.values():
            if doc.reserved:
                continue
            if KBW.RawDocument in doc.classes or str(doc.fm.get("immutable", "")).lower() == "true":
                self.g.add((doc.iri, KBW.layer, KBW.Raw))
                self.g.add((doc.iri, KBW.immutable, Literal(True)))
                # El `resource` de un documento bruto no es un tema del que hablar,
                # sino la obra de la que es transcripción literal.
                for target in self.g.objects(doc.iri, OKF.describes):
                    self.g.add((doc.iri, KBW.capturedFrom, target))
                    self.g.add((target, RDF.type, KBW.SourceWork))
            elif KBW.OverviewPage in doc.classes:
                self.g.add((doc.iri, KBW.layer, KBW.Contract))
            elif KBW.Page in doc.classes:
                self.g.add((doc.iri, KBW.layer, KBW.Synthesized))

    # -- orquestación ------------------------------------------------------

    def pass_materialize(self):
        """Afirma también las clases ancestras de cada tipo asignado.

        Sin esto, `?d a kbw:Page` no encuentra una página tipada kbr:MethodPage:
        ni SPARQL ni SHACL hacen inferencia de subclases por su cuenta. Se deja
        desactivado por defecto porque la información es redundante —está toda
        en el TBox— y engorda el fichero; actívalo cuando el grafo vaya a un
        almacén donde no se van a cargar las ontologías."""
        for doc in self.docs.values():
            for cls in list(self.g.objects(doc.iri, RDF.type)):
                for ancestor in self.onto.ancestors.get(cls, set()):
                    self.g.add((doc.iri, RDF.type, ancestor))
            if doc.topic is not None:
                for cls in list(self.g.objects(doc.topic, RDF.type)):
                    for ancestor in self.onto.ancestors.get(cls, set()):
                        self.g.add((doc.topic, RDF.type, ancestor))

    def run(self) -> Graph:
        self.pass_types()
        self.pass_frontmatter()
        self.pass_bodies()
        self.pass_layers()
        if self.materialize:
            self.pass_materialize()
        for prefix, ns in (("okf", OKF), ("kbw", KBW), ("prov", PROV), ("dcat", DCAT),
                           ("dcterms", DCTERMS), ("skos", SKOS), ("foaf", FOAF),
                           ("actor", ACTOR), ("kb", Namespace(self.base))):
            self.g.bind(prefix, ns)
        for onto_prefix, onto_ns in self.onto.g.namespaces():
            if onto_prefix and onto_prefix not in dict(self.g.namespaces()):
                self.g.bind(onto_prefix, onto_ns)
        return self.g


# --------------------------------------------------------------------------

def load_ontologies(paths: list[Path]) -> Graph:
    graph = Graph()
    for path in paths:
        graph.parse(path, format="turtle")
    return graph


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Proyecta un bundle OKF de ficheros markdown a RDF.")
    parser.add_argument("bundle", type=Path, help="directorio raíz del bundle")
    parser.add_argument("-o", "--output", type=Path, help="fichero de salida (por defecto: stdout)")
    parser.add_argument("--ontology", type=Path, nargs="*", default=None,
                        help="ficheros .ttl de ontología y perfiles (por defecto: ../ontology/*.ttl)")
    parser.add_argument("--base", help="IRI base del bundle; sobrescribe `base_iri` del index.md raíz")
    parser.add_argument("--format", default="turtle", help="formato de salida de rdflib")
    parser.add_argument("--materialize", action="store_true",
                        help="afirma también las clases ancestras, para almacenes sin las ontologías cargadas")
    parser.add_argument("--strict", action="store_true", help="sale con código 1 si hay avisos")
    parser.add_argument("--quiet", action="store_true", help="no imprime el resumen")
    args = parser.parse_args(argv)

    if not args.bundle.is_dir():
        print(f"error: {args.bundle} no es un directorio", file=sys.stderr)
        return 2

    onto_paths = args.ontology
    if onto_paths is None:
        default_dir = Path(__file__).resolve().parent.parent / "ontology"
        onto_paths = sorted(default_dir.glob("*.ttl"))
    if not onto_paths:
        print("error: no se encontró ninguna ontología que cargar", file=sys.stderr)
        return 2

    onto = OntologyMap(load_ontologies([Path(p) for p in onto_paths]))
    lifter = Lifter(args.bundle, onto, args.base, materialize=args.materialize)
    graph = lifter.run()

    data = graph.serialize(format=args.format)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(data, encoding="utf-8")
    else:
        sys.stdout.write(data)

    if not args.quiet:
        print(f"\n{len(lifter.docs)} documentos -> {len(graph)} triples "
              f"(base: {lifter.base})", file=sys.stderr)
        for warning in lifter.warnings:
            print(f"  aviso: {warning}", file=sys.stderr)
    return 1 if (args.strict and lifter.warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
