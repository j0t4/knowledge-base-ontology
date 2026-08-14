# Decisiones de diseño

Por qué la ontología es como es. Cada apartado es una bifurcación en la que se
podía haber ido por otro lado, con lo que se ganó y lo que se pagó.

---

## 1. Dos capas, no una

`okf-core.ttl` modela el **formato**: bundles, documentos, frontmatter,
procedencia, confianza, ciclo de vida, atestación. `kbw-core.ttl` modela el
**patrón de wiki**: ideas, entidades, obras fuente, aristas tipadas, citas,
contradicciones.

La separación no es cosmética. OKF es un formato de intercambio que no dice nada
sobre cómo se organiza el conocimiento: una wiki mantenida por un LLM es *una*
manera de llenarlo, no la única. Un bundle de catálogo de datos generado por una
tubería de exportación es perfectamente OKF y no tiene ni ideas ni
contradicciones. Cargar solo `okf-core.ttl` sigue siendo útil ahí.

Al revés también: si mañana el formato subyacente cambia, la capa de patrón
sobrevive casi intacta, porque describe cómo se relaciona el conocimiento, no
cómo se serializa.

---

## 2. El desdoblamiento documento / tema

**La decisión más importante, y la que más fácil habría sido equivocar.**

Una página como `concepts/piv-loop.md` es dos cosas a la vez:

- un **documento**: lo generó un agente el martes, lo verificó una persona,
  caduca en septiembre, deriva de tres fuentes;
- un **tema**: el bucle PIV, que se construye sobre otra idea, contrasta con una
  tercera y lo implementan dos herramientas.

Casi todos los sistemas que convierten wikis a RDF los funden en un solo nodo,
porque es más simple. El precio es que la ontología empieza a decir falsedades:
`prov:wasAttributedTo` sobre un concepto significaría que *la idea* la escribió un
LLM, cuando lo que escribió fue la página. Y `stale_after` sobre una idea no
quiere decir nada: caduca la descripción, no el bucle PIV.

Aquí el documento y el tema son nodos distintos unidos por `foaf:primaryTopic`.
La confianza y la procedencia se predican del documento; las aristas semánticas,
del tema. Las consultas sobre salud del corpus miran documentos; las consultas
sobre conocimiento miran temas; un salto une los dos mundos.

**Lo que cuesta:** un salto extra en muchas consultas y un grafo con
aproximadamente el doble de nodos principales.

**Lo que se gana:** que cada afirmación sea verdadera. Y una capacidad concreta
que la fusión impide: cuando el frontmatter trae `resource`, ese URI *es* el tema.
Dos bundles distintos que describan la misma herramienta convergen en el mismo
nodo sin ponerse de acuerdo en nada, mientras cada uno conserva sus propios
documentos con su propia procedencia.

---

## 3. SKOS solo donde es correcto

La instrucción era reutilizar vocabularios estándar, y se reutilizan PROV-O,
DCTERMS, DCAT, FOAF, schema.org y SKOS. Pero SKOS se aplica con cuidado.

`skos:related`, `skos:broader` y compañía declaran `skos:Concept` como dominio y
rango. Convertir las aristas de la wiki en subpropiedades suyas haría que
*cualquier* cosa relacionada —una herramienta, una persona, un laboratorio— fuera
inferida como concepto de tesauro. No es una contradicción lógica, pero
reintroduce por la puerta de atrás exactamente la confusión que el apartado 2
viene a resolver: la cosa del mundo y el concepto que la describe vuelven a ser
lo mismo.

Por eso:

- `kbw:Idea` **sí** es `skos:Concept`. Una técnica o un patrón son unidades de
  pensamiento; ahí SKOS encaja.
- `kbw:Entity` **no**. Una herramienta es una cosa, no un concepto.
- Las aristas tipadas son propiedades propias con dominio y rango `kbw:Topic`.
- El lifter añade `skos:related` y `skos:broaderTransitive` de forma
  **oportunista**: solo cuando ambos extremos resultan ser ideas.
- Las etiquetas y los temas del `index.md` sí son un `skos:ConceptScheme` de pleno
  derecho, porque eso es literalmente lo que son.

Donde no cabía duda, la reutilización es directa: `generated`/`verified` son
PROV puro (atribución y actividad cualificada), `sources[]` es una
`prov:Derivation` reificada, y los actores son `prov:Agent` con sus subclases.

---

## 4. Los niveles de confianza se derivan, no se guardan

OKF es explícito: registra las señales, nunca un veredicto. Una puntuación de
credibilidad es subjetiva, no portable entre consumidores y se queda obsoleta.

La ontología define `okf:HumanReviewedDocument`, `okf:MachineConfirmedDocument` y
`okf:UnverifiedDocument` como clases **definidas** por restricciones OWL, de modo
que su significado es formal y no una convención. Pero el veredicto operativo lo
calcula el lifter y lo materializa como `okf:trustTier`.

¿Por qué las dos cosas? Porque bajo mundo abierto, OWL no puede concluir «este
documento no está verificado»: la ausencia de una verificación no es su negación.
Las definiciones OWL dicen qué significan los niveles; SPARQL y SHACL, que operan
sobre el grafo cerrado que el lifter produce, dicen en cuál está cada documento.
Y como el nivel es redundante por construcción, un shape comprueba que concuerda
con las verificaciones que hay: si el lifter se equivocara, se vería.

---

## 5. Ningún nodo en blanco

Todo nodo intermedio —una referencia a fuente, una verificación, un parámetro,
una cita— recibe un IRI determinista derivado de la ruta del fichero.

Es más trabajo que emitir nodos en blanco y no aporta nada semánticamente. Aporta
algo operativo: el grafo vive junto a un repositorio de texto versionado, se
regenera constantemente, y un fichero con nodos en blanco produce un diff
ilegible en cada ejecución aunque el markdown no haya cambiado. Con IRIs
estables, el diff del RDF refleja exactamente el cambio del markdown.

---

## 6. Los shapes distinguen conformidad de disciplina

`shapes/okf-conformance.ttl` y `shapes/kbw-discipline.ttl` no son dos mitades del
mismo fichero: son dos cosas distintas.

OKF manda que un consumidor **no rechace** un bundle por enlaces rotos, índices
que falten, tipos desconocidos o campos opcionales ausentes. Respetar eso importa:
un validador que trate un enlace roto como error contradice el formato que dice
validar. Por eso la conformidad reserva `sh:Violation` para las tres reglas duras
y poco más.

La disciplina de wiki es otra cosa. Una base de conocimiento que se toma en serio
no se apoya en esa tolerancia: quiere cero enlaces rotos, cobertura de índice
completa y ninguna página huérfana. Eso es lo que comprueba el segundo fichero,
casi todo como aviso. Un aviso no dice «esto está mal»; dice «esto se está
degradando».

Es, esencialmente, el `lint.py` del patrón escrito de forma declarativa, con una
ventaja: las reglas están en un fichero que se lee, se versiona y se extiende sin
tocar código.

---

## 7. El lifter no sabe nada de ningún dominio

Habría sido más rápido cablear los tipos y los encabezados en Python. En su lugar,
el lifter aprende leyendo las anotaciones de las propias ontologías: `okf:typeName`,
`kbw:topicClass`, `kbw:subtypeName`, `kbw:sectionHeading`, `kbw:frontmatterKey`,
`kbw:subjectLevel`, `kbw:objectLevel`.

La consecuencia práctica es que llevar esto a un dominio nuevo —tu biblioteca, tus
reuniones, tus proveedores— es escribir un `.ttl` de treinta líneas. No hay
fichero de configuración aparte del vocabulario, que es donde esa información ya
tenía que estar de todos modos.

`profile-research.ttl` existe para demostrarlo, y es deliberadamente ajeno al
ejemplo de canales de YouTube del que parte todo esto: si el patrón solo
funcionara para aquel caso, no sería un patrón.

---

## 8. Lo que no se ha modelado, y por qué

- **El protocolo de ejecución de las atestaciones.** Los recibos y los veredictos
  son artefactos de tiempo de ejecución; OKF los deja explícitamente fuera del
  bundle y aquí también. La ontología modela el contrato, no la ejecución.
- **La atribución por afirmación como nodo.** Las notas al pie se registran como
  `okf:citesSourceId`, lo justo para comprobar mecánicamente que apuntan a una
  fuente que existe. Modelar cada afirmación como un nodo propio exigiría trocear
  la prosa, y eso es exactamente lo que el formato evita al mantener el cuerpo
  como markdown legible.
- **El camino de vuelta (RDF → markdown).** Elegiste `.md` como fuente única, así
  que la proyección es de un solo sentido. El grafo conserva la información
  suficiente para reconstruir casi todo el frontmatter, pero no la prosa, y una
  ida y vuelta que no conserva la prosa no es una ida y vuelta.
- **La integridad de las citas contra la capa bruta.** Comprobar que cada cita
  aparece de verdad en el documento bruto que dice, cerca del anclaje que declara,
  es la comprobación más valiosa de todas y no es expresable en SHACL: es
  comparación de texto. El grafo deja los datos servidos —`kbw:quoteText`,
  `kbw:locator`, `kbw:capturedFrom`— para que un script de veinte líneas la haga.
