---
okf_version: "0.2"
base_iri: https://kb.example.org/research/
---

# Recuperación y agentes — base de conocimiento de ejemplo

Bundle mínimo pero completo: ejercita todas las familias de OKF v0.2 y todo el
patrón de wiki de KBW. Existe para que el lifter y los shapes tengan algo real
contra lo que correr, no para enseñar nada sobre recuperación de información.

# Contrato

* [SCHEMA](SCHEMA.md) - el contrato que obedece cada página de este bundle.

# Métodos y conceptos

* [Recuperación aumentada por generación](concepts/retrieval-augmented-generation.md) - Recuperar pasajes de un índice externo y condicionar la generación con ellos.
* [Búsqueda agéntica](concepts/agentic-search.md) - Dejar que el agente emita sus propias consultas iterativamente en lugar de recuperar una vez.
* [Compactación de contexto](concepts/context-compaction.md) - Resumir el historial de trabajo para que quepa en la ventana sin perder lo decisivo.

# Entidades

* [MTEB](entities/mteb.md) - Banco de pruebas agregado para modelos de incrustación.
* [Índice vectorial denso](entities/indice-denso.md) - Estructura que almacena incrustaciones y responde consultas por vecino más cercano.
* [Rosa Nogales](entities/rosa-nogales.md) - Autora ficticia del paper de búsqueda agéntica de 2026.
* [Common Crawl](entities/common-crawl.md) - Volcado abierto y periódico de la web.
* [Laboratorio Ardilla](entities/ardilla-lab.md) - Grupo de investigación ficticio al que se atribuyen los papers de ejemplo.

# Fuentes

* [Lewis et al. (2020), RAG](sources/lewis-2020-rag.md) - El paper que fija la formulación canónica de la recuperación aumentada.
* [Ardilla Lab (2026), búsqueda agéntica](sources/ardilla-2026-agentic.md) - Sostiene que la recuperación en una pasada se queda corta en tareas de varios saltos.

# Computaciones atestadas

* [Recall@10 sobre MTEB](computations/recall-at-10.md) - La manera sancionada de calcular la métrica de recuperación que citan estas páginas.

# Capa bruta

* [raw/](raw/) - Extractos verbatim e inmutables de las fuentes.
