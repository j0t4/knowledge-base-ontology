---
type: "source"
title: "I've seen the Systemd code (It's been deleted)"
description: "Systemd añadió un campo birthdate y la interfaz de verificación de edad en su código (PR 40954) empujado por leyes de California, Colorado y Brasil; tras la reacción de la comunidad, los desarrolladores hicieron revert del cambio, aunque el debate real es qué puerta abrió."
youtube_id: "QP7VmekNEHo"
url: "https://www.youtube.com/watch?v=QP7VmekNEHo"
slug: "ive-seen-the-systemd-code-its-been-deleted"
published: "2026-04-05"
duration: "15:17"
recency_rank: 16
raw: "../raw/ive-seen-the-systemd-code-its-been-deleted.md"
tags: [systemd, verificacion-de-edad, privacidad, legislacion, userdb]
created: "2026-08-08"
updated: "2026-08-08"
---

# I've seen the Systemd code (It's been deleted)

Análisis del episodio en el que Systemd fusionó brevemente en su rama principal código de verificación de edad a nivel de sistema operativo. Contexto legal: Online Safety Act del Reino Unido (oct 2023), eIDAS 2.0 de la UE (mayo 2024), ley brasileña en vigor (17 mar 2026, multas de hasta 8,4 millones de euros), AB 1043 de California (vigor 1 ene 2027, señal de edad H en el setup) y SB 2651 de Colorado (rangos de edad 13-17/18+). El cambio: se almacena birthdate en userdb y se añade la interfaz org.freedesktop.login1.User AgeVerification. Reacción: hilos en Reddit y Hacker News, forks de protesta como 'Systemd No age verification' y 'Liberated Systemd' de Jeffrey Sardina. Los desarrolladores revirtieron el commit semanas después con argumentos de privacidad, riesgo de normalizar controles, jurisdicción y requisito de facto. Mensaje de Lennart Poettering: es solo un campo opcional en un objeto JSON, no un motor de políticas. El autor compila Systemd desde el commit para demostrar 'homectl --create user demo --birthdate' y muestra cómo un navegador podría consultar el bus. Cierra con su opinión: el debate no es el qué sino el cómo; su sistema era ciego y no quiere entregar la edad.

## Concepts covered

- [Verificación de edad a nivel de sistema operativo](../concepts/verificacion-de-edad-en-so.md)
- [Campo birthdate en userdb](../concepts/birthdate.md)
- [Age signal y rangos de edad](../concepts/age-signal.md)
- [Fork de protesta](../concepts/fork-de-protesta.md)
- [El revert de los desarrolladores de Systemd](../concepts/revert-de-systemd.md)

## Entities

- [systemd](../entities/tools/systemd.md)
- [Lennart Poettering](../entities/people/lennart-poettering.md)
- [XDG Desktop Portal](../entities/tools/xdg-desktop-portal.md)
- [systemd-homed](../entities/tools/systemd-homed.md)

## Key moments

- **[0:01:22]** Contexto legal: Online Safety Act (2023), eIDAS 2.0 (2024)
- **[0:02:00]** Brasil, California (AB 1043) y Colorado (SB 2651): leyes que apuntan al sistema operativo
- **[0:04:35]** El PR 40954 fusionado en la rama principal de Systemd: birthdate en userdb y interfaz AgeVerification
- **[0:05:26]** Explota la comunidad: hilos en Reddit y Hacker News, forks de protesta
- **[0:07:14]** Los desarrolladores revierten el commit y explican sus razones
- **[0:09:45]** Mensaje de Lennart Poettering: es solo un campo opcional, no un motor de políticas
- **[0:10:53]** Demo en Fedora 44: compilar Systemd y crear un usuario con --birthdate
- **[0:13:49]** El debate real: qué puerta ha abierto este cambio en la infraestructura

## Transcript

[Raw transcript](../raw/ive-seen-the-systemd-code-its-been-deleted.md)
