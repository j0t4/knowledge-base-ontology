---
type: "source"
title: "CmdChallenge 17"
description: "CmdChallenge 17: extraer todas las direcciones IP de los ficheros access.log* con grep -rE y el patrón '([0-9]{1,3}\\.){3}[0-9]{1,3}', o con find + xargs grep / find -exec grep."
youtube_id: "iTkCjGzq_sA"
url: "https://www.youtube.com/watch?v=iTkCjGzq_sA"
slug: "cmdchallenge-17"
published: "2024-10-08"
duration: "2:15"
recency_rank: 100
raw: "../raw/cmdchallenge-17.md"
tags: [cmdchallenge, grep, regex, ips, find, xargs]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 17

Resolución de CmdChallenge 17 (nivel escorpión): extraer todas las direcciones IP de los archivos que empiezan con el nombre access.log, imprimiendo una dirección IP por línea. La parte compleja es el patrón para la IP. Solución: grep con el operando -r para acceder recursivamente al interior de los ficheros, y expresiones extendidas para el matching; el patrón va sobre IPs y extrae las IPs eliminando los strings alrededor. Abriendo comillas simples: una IP tiene cuatro bloques separados por tres puntos; cada bloque puede estar formado de uno a tres dígitos, los dígitos compuestos de 0 a 9, y esto se repite entre una y tres veces; además hay que añadirle el escape y el punto, pero esto queremos que se repita varias veces, con lo cual le indicamos con un paréntesis alrededor que esto se va a producir mínimo tres veces, y hay que añadir una cuarta, que es exactamente lo mismo y sin punto al final: '([0-9]{1,3}\.){3}[0-9]{1,3}'. Otra opción: find access.log* y dos variantes: la más fácil, una tubería con xargs grep (aquí no se usa -r porque no hace falta ir recursivamente); y la otra variante, find -exec grep con las llaves y el escape punto y coma, sintaxis que hay que saber.

## Concepts covered

- [Patrón regex de una IP](../concepts/patron-ip.md)
- [grep -r con expresiones extendidas](../concepts/grep-recursivo.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:36]** grep -rE: recursivo con expresiones extendidas
- **[0:00:51]** Patrón de IP: cuatro bloques de 1-3 dígitos separados por puntos escapados
- **[0:01:24]** Variantes: find + xargs grep, y find -exec grep

## Transcript

[Raw transcript](../raw/cmdchallenge-17.md)
