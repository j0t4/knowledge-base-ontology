---
type: "source"
title: "01 Comando MAN"
description: "El comando man es el paginador de los manuales del sistema: se usa con cualquier comando desconocido, tiene secciones (normalmente la 1 o la 8), navegación tipo less (q, h, flechas, z/Z, g/G), búsqueda con / + n/N, y opciones -f, -k y -K; acrónimo RTFM."
youtube_id: "-8fLceiKn7A"
url: "https://www.youtube.com/watch?v=-8fLceiKn7A"
slug: "01-comando-man"
published: "2023-08-02"
duration: "1:42"
recency_rank: 129
raw: "../raw/01-comando-man.md"
tags: [man, manual, less, documentacion, rtfm]
created: "2026-08-08"
updated: "2026-08-08"
---

# 01 Comando MAN

Primer comando exprés de la serie: man, básico e indispensable en entornos Unix, la interfaz o paginador de los manuales del sistema. Usa man con cualquier comando u orden desconocida en la línea de comandos para obtener información del uso del mismo. Debes saber que no todos los programas tienen entrada en man, y que un programa puede tener varias secciones del manual con propósitos diferentes: normalmente solo te hará falta ver la sección que por defecto man te ofrece, como la 1 o la 8, relacionadas directamente con la shell, pero debes conocer que algunos programas ofrecen secciones de otros tipos, y también se pueden consultar; usa -a para presentar todas las secciones de un comando una detrás de otra. Una vez dentro de la página del manual: q para salir; H para obtener ayuda; teclas de dirección arriba y abajo para subir o bajar una línea; z y Z minúsculas para avanzar una ventana hacia adelante o hacia atrás; g y G minúscula y mayúscula para ir al final o al principio de la página. Todas ellas son opciones del comando less, que es el paginador usado por defecto por man. Para buscar dentro de una página usa la barra o slash seguido de una cadena de texto o patrón: man admite expresiones regulares; n minúscula repite la última búsqueda hacia adelante, y N mayúscula hacia atrás; para eliminar el resaltado que nunca se va, la tecla escape más una minúscula. Opciones interesantes: -f minúscula muestra solo la descripción breve de la entrada del manual y todas las secciones disponibles del mismo; -k minúscula busca palabras clave en la descripción corta de todos los programas incluidos en el manual; -K mayúscula busca palabras clave en todas, repito todas, las páginas del manual, y lo hace por fuerza bruta. El acrónimo: RTFM, read the fucking manual.

## Concepts covered

- [El comando man](../concepts/man.md)
- [Navegar y buscar en man](../concepts/man-navegacion.md)
- [Opciones de man](../concepts/man-opciones.md)

## Entities

- [man](../entities/tools/man.md)

## Key moments

- **[0:00:16]** No todos los programas tienen entrada en man; un programa puede tener varias secciones
- **[0:00:30]** Navegación: q salir, H ayuda, flechas, z/Z, g/G — opciones del paginador less
- **[0:00:47]** Búsqueda con / + patrón (admite regex), n/N para repetir, escape + . para quitar el resaltado
- **[0:01:17]** Opciones: -f descripción breve, -k palabras clave en descripciones, -K fuerza bruta en todas las páginas

## Transcript

[Raw transcript](../raw/01-comando-man.md)
