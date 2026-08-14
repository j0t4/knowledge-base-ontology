# Consultas de ejemplo — sec2john

Diez consultas SPARQL sobre `examples/sec2john-kb`, en el mismo espíritu que
las de `queries/` para `research-bundle`: cada una es una pregunta que el
markdown solo no responde sin abrir decenas de páginas a mano.

Se ejecutan contra el grafo proyectado o directamente contra el bundle:

```bash
python tools/okf_lift.py examples/sec2john-kb -o examples/sec2john-kb.ttl
python tools/okf_query.py examples/sec2john-kb.ttl queries/sec2john/*.rq
```

| Consulta | Pregunta |
|---|---|
| `01-vecindario-de-un-tema.rq` | El vecindario tipado de "chroot", saliente y entrante. |
| `02-herramientas-transversales.rq` | Qué herramientas implementan más conceptos distintos. |
| `03-que-ensena-una-fuente.rq` | Qué cubre un vídeo, con su transcripción e id de YouTube. |
| `04-fuentes-mas-recientes-de-un-tema.rq` | De los vídeos que tratan un tema, ¿cuál es el más nuevo? |
| `05-conceptos-sin-herramienta.rq` | Conceptos bien enseñados que aún no tienen página de herramienta. |
| `06-personas-y-organizaciones.rq` | Catálogo corto de personas/organizaciones citadas. |
| `07-puentes-ocultos.rq` | Pares de conceptos sin `## Related` entre sí que comparten herramienta. |
| `08-distros-mas-citadas.rq` | Cuántos vídeos cubren cada organización de tipo distro. |
| `09-temas-mas-tratados.rq` | Qué etiquetas dominan, en vídeos y en conceptos. |
| `10-series-del-canal.rq` | Los 129 vídeos agrupados por serie, derivando la serie del título. |

## Hallazgo: el tema más tratado

`09` y `10` responden juntas, y por separado engañan. La etiqueta más frecuente
en vídeos es `cmdchallenge` (39), pero es un **formato**: sus retos enseñan awk,
find, grep y expansión de shell, no "cmdchallenge". La materia dominante es
**bash y la línea de comandos** — 25 vídeos etiquetados, y sobre todo **72
conceptos**, casi el triple que la siguiente (`kernel`, 25).

Sumando las series shell-céntricas (CmdChallenge 39 + `#! Bash` 18 + comandos
exprés 13) salen **70 de 129 vídeos, el 54 % del canal**. El segundo bloque, ya
lejos, es arranque e internals: kernel 25, systemd 14, GRUB 10, boot 10, UEFI 9.

La comparación entre las dos columnas de `09` dice algo que ninguna sola diría:
15 vídeos de directorios producen 20 conceptos (uno por directorio, sin
solaparse) y 25 de bash producen 72. Vídeos altos con conceptos bajos = serie
repetitiva; al revés = tema denso tratado pocas veces.

## Hallazgo: la distro preferida de sec2john

Ninguna propiedad del grafo dice "distro preferida" — OKF no almacena juicios,
solo señales objetivas (§ver `docs/design-decisions.md`). La respuesta sale de
cruzar tres señales, dos textuales y una estructural:

1. **Es la base de su propia distro.** En *I lend my hands to AI to create
   this Linux Distro* construye Axiom Linux sobre Arch y lo justifica en sus
   propias palabras (citado en `entities/organizations/arch-linux.md`):
   > "Escogí Arch porque Axiom Linux no es una distribución para un usuario
   > que busca que funcione por defecto... Arch es el único que nos permite
   > construir una distribución que sea nada más y nada menos que lo
   > necesario."
2. **Es lo que corre en su máquina real**, confirmado de pasada en un vídeo
   sin relación (el tutorial de chroot): "sé que aquí hay un Arch Linux
   instalado que es funcional."
3. **Contraste estructural** (`08-distros-mas-citadas.rq`): Arch empata en
   cobertura (2 vídeos) con Bazzite, Pop!_OS, Canonical y F-Droid, pero esas
   apariciones son de otra naturaleza — recomendaciones neutrales para
   terceros en una guía de gaming, o una crítica explícita del autor a
   Canonical/Ubuntu ("no se siente una distribución totalmente libre, por la
   correa de los snaps"). Ninguna otra distro tiene una cita de posesión
   ("mi distro", "está instalado aquí") como Arch.

Sin un campo modelado para "preferencia", la pregunta se responde igual:
SPARQL localiza las señales objetivas y la síntesis final la hace quien
pregunta — que es exactamente el reparto de trabajo que OKF pide.
