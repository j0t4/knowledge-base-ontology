# Especificación de mapeo: de markdown a RDF

Reglas normativas que sigue `tools/okf_lift.py` para proyectar un bundle OKF a un
grafo RDF conforme a `ontology/okf-core.ttl` y `ontology/kbw-core.ttl`.

Principio rector: **los `.md` son la fuente de verdad y el RDF es una proyección
regenerable**. Nada del grafo se edita a mano. Si el grafo y el markdown
discrepan, el markdown gana y el grafo se vuelve a generar.

---

## 1. Identidad: cómo se acuñan los IRIs

El IRI base del bundle sale, por orden de preferencia, de: el argumento `--base`,
la clave `base_iri` del frontmatter del `index.md` raíz, o un valor por defecto
derivado del nombre del directorio.

| Cosa | IRI |
|---|---|
| Bundle | `<base>` |
| Directorio | `<base><ruta>/` |
| Documento | `<base><ruta sin .md>` |
| Tema (con `resource`) | el propio valor de `resource` |
| Tema (sin `resource`) | `<IRI del documento>#topic` |
| Etiqueta | `<base>tags/<slug>` |
| Referencia a fuente | `<IRI doc>#source-<id o índice>` |
| Ventana de uso | `<IRI de la referencia>-window` |
| Verificación | `<IRI doc>#verified-<i>` |
| Parámetro | `<IRI doc>#param-<nombre>` |
| Ejecutor / atestador | `<IRI doc>#executor`, `<IRI doc>#attester` |
| Cita | `<IRI doc>#quote-<i>` |
| Contradicción | `<IRI doc>#contradiction-<i>` |
| Campo no reconocido | `<IRI doc>#field-<clave>` |
| Entrada de registro | `<IRI log>#entry-<fecha>-<i>` |
| Actor | `https://w3id.org/okf/actor/{human,process,team,agent,other}/<id>` |

Dos consecuencias que conviene tener presentes:

- **La ruta del fichero es la identidad.** Renombrar un `.md` cambia el IRI de
  todo lo que cuelga de él. Es el mismo compromiso que ya asume OKF al definir el
  identificador de un concepto como su ruta.
- **No hay nodos en blanco.** Todo recibe un IRI determinista, de modo que dos
  ejecuciones sobre el mismo bundle producen ficheros idénticos y el diff de un
  cambio en el markdown se lee en el RDF. Un grafo con nodos en blanco no es
  diffable, y aquí el grafo vive junto a un repositorio de texto versionado.

Los actores viven en un espacio de nombres **global**, no del bundle: `human:jota`
es la misma persona en dos bundles distintos, y eso es justamente lo que permite
preguntar qué ha verificado alguien a lo largo de toda una organización.

---

## 2. Frontmatter

### 2.1 Claves del núcleo OKF

| Clave | Sujeto | Predicado | Notas |
|---|---|---|---|
| `type` | documento | `okf:frontmatterType` (literal) **y** `rdf:type` | El literal se conserva siempre; el `rdf:type` se resuelve por `okf:typeName`. Un tipo desconocido no es error: se trata como concepto genérico. |
| `title` | documento / tema | `dcterms:title` / `rdfs:label` + `skos:prefLabel` | |
| `description` | documento / tema | `dcterms:description` / `skos:definition` | |
| `resource` | documento | `okf:describes` (⊑ `foaf:primaryTopic`) | Además **fija la identidad del tema** (§1). |
| `tags` | documento | `dcat:keyword` (literal) + `okf:hasTag` → `skos:Concept` | Las etiquetas forman un `skos:ConceptScheme` en `<base>tags/`. |
| `created` / `updated` | documento | `dcterms:created` / `dcterms:modified` | |
| `generated.by` | documento | `okf:generatedBy` → actor | ⊑ `prov:wasAttributedTo` |
| `generated.at` | documento | `okf:generatedAt` | ⊑ `prov:generatedAtTime` |
| `timestamp` | documento | `okf:generatedAt` | Respaldo v0.1, solo si no hay `generated`. |
| `verified` | documento | `okf:wasVerifiedBy` → `okf:Verification` | Un mapa suelto se trata como lista de un elemento. Cada verificación lleva `prov:wasAssociatedWith` y `prov:endedAtTime`. Se añaden el atajo `okf:verifiedByActor` y el `okf:trustTier` derivado. |
| `status` | documento | `okf:status` → individuo | Ausente ⇒ `okf:Stable`, materializado. |
| `stale_after` | documento | `okf:staleAfter` (`xsd:date`) | |
| `sources[]` | documento | `okf:hasSourceReference` → `okf:SourceReference` | Ver §2.2. |
| `usage_window` | referencia | `okf:usageWindow` | La ventana compartida solo se aplica a entradas que tienen `usage_count`. |
| `subtype` | tema | afina la clase | Vía `kbw:subtypeName`. |
| `runtime` `parameters` `computation` `executor` `attester` | documento | familia de atestación | Ver §2.3. |
| `okf_version`, `base_iri` | bundle | `okf:okfVersion`, IRI base | Solo en el `index.md` raíz. |
| *cualquier otra* | documento | `okf:extraField` → `okf:ExtraField` | Ver §2.4. |

### 2.2 La familia `sources`

Cada entrada se desdobla en dos nodos, y la separación es deliberada:

- La **referencia** (`okf:SourceReference`, ⊑ `prov:Derivation`) lleva lo que solo
  tiene sentido en el contexto de esta cita: `okf:sourceId` y el
  `okf:usageCount` medido en su ventana.
- La **fuente** (`okf:Source`) lleva sus señales intrínsecas: `dcterms:title`,
  `okf:sourceAuthor`, `dcterms:modified`.

Un recuento de uso es una medición hecha desde este bundle, en una ventana
concreta; la autoría y la fecha de modificación son de la fuente y no cambian
según quién la cite. Además se emite el atajo `okf:derivedFromSource`
(⊑ `prov:wasDerivedFrom`), definido en la ontología como cadena de propiedades.

El `resource` de una entrada se clasifica así:

1. URL absoluta ⇒ `okf:Source` con ese IRI.
2. Ruta que resuelve a un documento del bundle ⇒ ese documento, tipado además
   como `okf:Source`. **Aquí es donde la credibilidad se propaga**: la fuente es
   un concepto que a su vez tiene sus propias `sources`, y basta recorrer el
   grafo hacia atrás.
3. Ruta que no resuelve ⇒ IRI dentro del bundle, sin más.
4. Texto sin barras ⇒ `okf:ScopeDescriptor`: una población o ámbito que un
   consumidor no puede abrir, solo razonar sobre ella.

### 2.3 Computaciones atestadas

`runtime` → `okf:runtimeName`; cada parámetro → `okf:Parameter` con su
`okf:position` (fidelidad de ida y vuelta, sin carga semántica); `executor` →
`okf:Executor` con `okf:executorResource` y un `okf:receiptField` por campo del
recibo; `attester` → `okf:Attester`.

La computación llega por una de dos vías, nunca por las dos: el fichero que
señala `computation` (`okf:computationResource`) o el bloque de código bajo
`# Computation` en el cuerpo (`okf:computationText`).

Lo que **no** aparece en el grafo son los recibos ni los veredictos: son
artefactos de tiempo de ejecución y no se almacenan en el bundle.

### 2.4 Claves no reconocidas

Se conservan reificadas —`okf:extraField` → `okf:ExtraField` con `okf:fieldName`
y uno o varios `okf:fieldValue`— en vez de inventar predicados en un espacio de
nombres improvisado. Así se cumple el mandato de OKF de preservar las claves
desconocidas al ir y volver, sin ensuciar el vocabulario.

Si una de esas claves resulta ser importante en tu dominio, deja de ser
desconocida en cuanto una propiedad de tu perfil la declara con
`kbw:frontmatterKey`.

---

## 3. Cuerpo

| Construcción markdown | RDF |
|---|---|
| Cualquier enlace a otro documento | `okf:linksTo` |
| Enlace relativo que no resuelve | `okf:unresolvedLinkTarget` (literal) |
| Enlace bajo un encabezado declarado con `kbw:sectionHeading` | la propiedad tipada correspondiente |
| `[^etiqueta]` usada en el texto | `okf:citesSourceId` |
| `[^etiqueta]: ...` (definición) | se ignora: la información ya está en `sources` |
| `> [anclaje] texto` | `kbw:Quotation` con `kbw:locator` y `kbw:quoteText` |
| `> **Contradicción:** texto` | `kbw:Contradiction`, con los enlaces del párrafo como fuentes enfrentadas |
| Bloque de código bajo `# Computation` | `okf:computationText` |
| Enlaces en un `index.md` | `okf:indexes` |
| `## YYYY-MM-DD` + `* **Tipo**: texto` en `log.md` | `okf:LogEntry` con `dcterms:date`, `okf:entryKind`, `rdfs:comment` y `okf:mentions` |

Los bloques de código vallados se saltan al buscar enlaces y encabezados, de modo
que un ejemplo de markdown dentro de una página no contamina el grafo.

### 3.1 El tipado de aristas por encabezado

Es el mecanismo que recupera lo que OKF deja fuera. En OKF un enlace afirma que
*hay* una relación, pero no cuál; el patrón de wiki recupera el tipo por
convención de secciones, y aquí esa convención se declara en la ontología:

```turtle
kbw:contrastsWith kbw:sectionHeading "Contrasts with" , "Contrasta con" .
```

Cuando un mismo encabezado alimenta varias propiedades posibles, se elige la
compatible con el dominio y el rango declarados. `## Tools` bajo una idea produce
`kbw:implementedBy`; el mismo encabezado bajo una entidad, no.

Cada propiedad declara además a qué nivel se ancla cada extremo
(`kbw:subjectLevel` / `kbw:objectLevel`, por defecto `topic`). Así `## Sources`
enlaza documento con documento, mientras que `## Contrasts with` enlaza tema con
tema, que es donde esas relaciones tienen sentido (ver
[decisiones de diseño](design-decisions.md)).

---

## 4. Extender a un dominio nuevo

Un perfil de dominio es un `.ttl` más. El lifter lo carga y se adapta solo: no hay
configuración aparte del código ni código que tocar.

| Quiero… | Anotación | Se declara sobre |
|---|---|---|
| un `type` nuevo | `okf:typeName "paper"` | la clase de documento |
| que ese tipo tenga tema propio | `kbw:topicClass kbr:Paper` | la clase de documento |
| un valor de `subtype` | `kbw:subtypeName "benchmark"` | la clase de tema |
| una arista tipada nueva | `kbw:sectionHeading "Evaluated on"` | la propiedad |
| una clave de frontmatter nueva | `kbw:frontmatterKey "doi"` | la propiedad |
| un alias de dominio sobre una propiedad genérica | `kbw:frontmatterKey "papers"` | la propiedad genérica existente |
| anclar un extremo al documento | `kbw:subjectLevel "document"` | la propiedad |

`ontology/profile-research.ttl` ejercita las seis. Quítalo y el bundle sigue
siendo válido: pierde detalle semántico, no conformidad.

---

## 5. Trampas conocidas

**La inferencia de subclases no es gratis.** Ni SPARQL ni SHACL la hacen por su
cuenta. Una página tipada `kbr:MethodPage` **no** responde a `?d a kbw:Page` a
menos que (a) la consulta use `a/rdfs:subClassOf*`, (b) el TBox esté cargado junto
a los datos y el motor haga inferencia, o (c) se proyecte con `--materialize`,
que afirma también las clases ancestras. Las consultas de `queries/` usan la
opción (a), que funciona en los tres casos.

**`xsd:date(...)` no evalúa en rdflib.** Las comparaciones de frescura se hacen
léxicamente sobre la forma ISO, que ordena igual que como fecha. En un almacén
con soporte completo puedes reescribirlas con el cast.

**`sh:severity` se declara en el shape, no en el constraint SPARQL.** Poner la
severidad dentro de un `sh:sparql` la ignora silenciosamente y todo sale como
violación. Por eso cada comprobación SPARQL vive en su propio `sh:NodeShape`.

**La ausencia significa algo.** Un documento sin `verified` no está mal formado:
está sin verificar, que es distinto y perfectamente consumible. Los shapes
reservan `sh:Violation` para las tres reglas duras de la §11 de OKF; todo lo demás
es aviso o información.
