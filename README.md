# Ontología RDF/OWL para bases de conocimiento en markdown

Una ontología, unos shapes de validación y un proyector para bases de conocimiento
construidas sobre **ficheros `.md` con frontmatter YAML**, siguiendo el
[Open Knowledge Format](docs/open_knowledge_format.md) y el patrón de
[wiki mantenida por un LLM](docs/karpathy_knowledge_wiki.md).

Es genérica: sirve para cualquier corpus con esos principios, no para uno concreto.
El [ejemplo de canales de YouTube](docs/cole_medin_kb_schema.md) que inspira todo
esto se ha usado como fuente de requisitos, no como plantilla.

**Los `.md` siguen siendo la fuente de verdad.** El grafo RDF es una proyección
regenerable que se tira y se vuelve a hacer. Nada obliga a cambiar cómo escribes
ni cómo edita el agente.

## Qué aporta el RDF a un formato que ya funciona

OKF deja los enlaces **deliberadamente sin tipar**: un enlace afirma que hay una
relación, no cuál. El patrón de wiki recupera esa semántica por convención —el
encabezado de sección bajo el que cae el enlace—, pero solo dentro de la cabeza de
quien lee. Aquí queda explícita, con dominio, rango, inversa y simetría.

A partir de ahí aparecen preguntas que el markdown solo no responde:

- ¿Qué tengo que entender antes de esto? *(cierre transitivo de prerrequisitos)*
- Si esta fuente resulta falsa, ¿cuántas páginas se caen, y cuántas de ellas
  estaban revisadas por un humano?
- Enséñame todo lo que la base de conocimiento sabe que está en disputa.
- ¿Qué cifras puedo mostrar hoy sin que hayan caducado?

Todas están en [`queries/`](queries/), resueltas.

## Empezar

```bash
pip install rdflib pyyaml pyshacl

# proyectar un bundle a RDF
python tools/okf_lift.py examples/research-bundle -o grafo.ttl

# validar conformidad OKF + disciplina de wiki
python tools/okf_validate.py examples/research-bundle

# lanzar las consultas de ejemplo
python tools/okf_query.py examples/research-bundle --all
```

Sobre tu propio bundle, lo mismo cambiando la ruta. Si el `index.md` raíz declara
`base_iri`, se usa ese; si no, se pasa con `--base`.

## Qué hay aquí

```
ontology/
  okf-core.ttl            capa de FORMATO: bundle, documentos, frontmatter,
                          procedencia, confianza, ciclo de vida, atestación
  kbw-core.ttl            capa de CONTENIDO: ideas, entidades, obras fuente,
                          aristas tipadas, citas, contradicciones
  profile-research.ttl    perfil de dominio de ejemplo (literatura científica)

shapes/
  okf-conformance.ttl     las reglas de OKF v0.2, respetando su permisividad
  kbw-discipline.ttl      el `lint.py` del patrón, en forma declarativa

tools/
  okf_lift.py             markdown -> RDF
  okf_validate.py         validación SHACL con informe legible
  okf_query.py            ejecuta las consultas SPARQL

queries/                  ocho consultas que justifican el ejercicio
examples/research-bundle/ bundle completo que ejercita todas las familias
docs/
  mapping-spec.md         reglas normativas de proyección .md -> RDF
  design-decisions.md     por qué la ontología es como es
```

Los cuatro documentos de partida (OKF, el patrón de wiki y el ejemplo de Cole
Medin) siguen en `docs/`.

## Las tres decisiones que conviene conocer antes de tocar nada

**Documento y tema son nodos distintos.** `concepts/piv-loop.md` es a la vez un
fichero que escribió un agente el martes y una idea que se construye sobre otra.
Fundirlos haría que la ontología dijera falsedades («la idea la generó un LLM»),
así que van separados y unidos por `foaf:primaryTopic`. La confianza y la
procedencia cuelgan del documento; las aristas semánticas, del tema.

**El lifter no sabe nada de ningún dominio.** Aprende qué clases, encabezados y
claves existen leyendo anotaciones de las propias ontologías. Llevar esto a otro
dominio es escribir un `.ttl`, no tocar Python. Ver
[cómo extender](docs/mapping-spec.md#4-extender-a-un-dominio-nuevo).

**Un aviso no es un error.** OKF manda tolerar enlaces rotos, índices ausentes y
tipos desconocidos. Los shapes lo respetan: `sh:Violation` solo para las reglas
duras del formato; la disciplina de wiki avisa, no rechaza.

Los porqués completos, en [decisiones de diseño](docs/design-decisions.md).

## Espacios de nombres

| Prefijo | IRI |
|---|---|
| `okf:` | `https://w3id.org/okf/ns#` |
| `kbw:` | `https://w3id.org/kbw/ns#` |
| `kbr:` | `https://w3id.org/kbw/profile/research#` |

Son **provisionales**: `w3id.org` exige registrar la redirección con una pull
request. Si vas a publicar esto, sustitúyelos por un espacio de nombres bajo tu
control antes de que ningún dato dependa de ellos:

```bash
grep -rl 'w3id.org/okf' ontology shapes tools queries \
  | xargs sed -i 's|https://w3id.org/okf|https://TU-DOMINIO/okf|g'
```

Los IRIs de instancia (los de tu bundle) son independientes: salen de `base_iri`.

## Estado

Probado de extremo a extremo sobre `examples/research-bundle`: 23 documentos, 787
triples, cero violaciones y las ocho consultas devolviendo resultados. Los shapes
se han contrastado además contra un bundle deliberadamente roto para comprobar que
no son vacuos.

Lo que **no** cubre, y por qué, está en el
[apartado 8 de las decisiones de diseño](docs/design-decisions.md#8-lo-que-no-se-ha-modelado-y-por-qué).
