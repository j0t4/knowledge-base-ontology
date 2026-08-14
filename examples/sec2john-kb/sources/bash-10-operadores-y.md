---
type: "source"
title: "#! Bash 10 - Operadores ; &, || y &&"
description: "Los operadores de la línea de comandos: el punto y coma encadena comandos secuenciales, el ampersand simple lanza en segundo plano, && ejecuta el segundo solo si el primero tiene éxito y || busca el primer comando que funcione; combinables para flujos."
youtube_id: "IO8dp-XGY3U"
url: "https://www.youtube.com/watch?v=IO8dp-XGY3U"
slug: "bash-10-operadores-y"
published: "2024-11-18"
duration: "2:48"
recency_rank: 82
raw: "../raw/bash-10-operadores-y.md"
tags: [bash, operadores, and, or, ampersand, punto-y-coma, exit-status]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 10 - Operadores ; &, || y &&

Lección sobre los operadores de la línea de comandos: ; & && y ||. El salto de línea tras pulsar intro es la señal para que el intérprete ejecute la instrucción. El punto y coma sirve para encadenar instrucciones que se van a ejecutar secuencialmente: la shell espera a que un comando termine para ejecutar el siguiente (echo, sleep 3, echo fin). Para instrucciones no secuenciales se usa el ampersand simple como final de línea: el primer comando se ejecuta, el segundo (p.ej. sleep) se lanza en segundo plano en una subshell, y el tercero se ejecuta sin esperar a que acabe — es un comando asíncrono. Todos los comandos tienen un estado a su salida: si es cero, el comando se ejecutó exitosamente; si no es cero, ha ocurrido algún problema. Con el doble ampersand (&&) se expresa: si el primer comando no tiene éxito, no se ejecutará el segundo (p.ej. crear un fichero en una carpeta sin permisos y luego escribir en él). Con el doble pipe (||) en una cadena de izquierda a derecha se busca el primer comando que se ejecute correctamente y se termina ignorando el resto (p.ej. comprobar si un fichero existe y si no ejecutar la siguiente instrucción). Combinando and y or se definen flujos: si el fichero existe escribe 'existe', si no, escribe 'no existe'.

## Concepts covered

- [El punto y coma (;)](../concepts/operador-punto-y-coma.md)
- [El ampersand simple (&)](../concepts/operador-ampersand.md)
- [El doble ampersand (&&)](../concepts/operador-and.md)
- [El doble pipe (||)](../concepts/operador-or.md)

## Entities


## Key moments

- **[0:00:36]** El punto y coma encadena instrucciones secuenciales: la shell espera a que termine cada una
- **[0:00:56]** El ampersand simple lanza en segundo plano, en una subshell, sin esperar
- **[0:01:32]** && : si el primer comando no tiene éxito, no se ejecuta el segundo
- **[0:01:50]** || : busca el primer comando que se ejecute correctamente e ignora el resto
- **[0:02:08]** Combinar && y || para definir flujos condicionales

## Transcript

[Raw transcript](../raw/bash-10-operadores-y.md)
