---
type: "source"
title: "Termux: everything you need to know"
description: "Termux convierte un móvil Android sin root en un entorno Linux real con compiladores nativos, acceso al hardware y escritorios gráficos completos."
youtube_id: "fyV8jjaoZMI"
url: "https://www.youtube.com/watch?v=fyV8jjaoZMI"
slug: "termux-everything-you-need-to-know"
published: "2026-08-04"
duration: "18:43"
recency_rank: 1
raw: "../raw/termux-everything-you-need-to-know.md"
tags: [termux, android, linux, proot, x11]
created: "2026-08-08"
updated: "2026-08-08"
---

# Termux: everything you need to know

Recorrido completo por Termux: qué es (emulador de terminal + entorno Linux construido sobre el kernel de Android, sin virtualización), requisitos de hardware (Android 5-12, NEON SIMD obligatorio, 300MB libres), cómo instalarlo correctamente (F-Droid o GitHub, nunca Google Play, sin mezclar fuentes), y su ecosistema de paquetes: Termux:API (hardware del móvil), Termux:Styling, Termux:Float, Termux:Boot, X11 (servidor gráfico) y proot-distro (contenedores con Ubuntu). Demuestra en directo un escritorio XFCE nativo y Ubuntu 24.04 con MATE dentro de proot-distro, y cierra con usos reales (desarrollo de bolsillo, servidores locales, sandbox, automatización) y límites honestos (sin Docker nativo, sin 3D pesado, navegación limitada).

## Concepts covered

- [Linux en Android sin root](../concepts/linux-on-android.md)
- [Librería C de Android (Bionic)](../concepts/bionic-libc.md)
- [proot-distro](../concepts/proot-distro.md)
- [Ecosistema de paquetes de Termux](../concepts/termux-package-ecosystem.md)

## Entities

- [Termux](../entities/tools/termux.md)
- [Termux:API](../entities/tools/termux-api.md)
- [Termux:X11](../entities/tools/termux-x11.md)
- [F-Droid](../entities/organizations/f-droid.md)
- [ADB (Android Debug Bridge)](../entities/tools/adb.md)

## Key moments

- **[0:01:15]** Qué es Termux: emulador de terminal + entorno Linux, librería C Bionic, gestor de paquetes propio basado en apt
- **[0:03:29]** Requisito NEON SIMD: sin él los paquetes no funcionan
- **[0:04:24]** No instalar desde Google Play: versión obsoleta; F-Droid o GitHub, sin mezclar fuentes
- **[0:08:28]** Termux:API: battery status, vibrate, torch, notificaciones, cámara
- **[0:11:53]** Entorno de programación: clang, make, gdb; compilar C en el móvil
- **[0:12:10]** Servidor gráfico X11 + escritorio XFCE en Termux
- **[0:14:34]** proot-distro: Ubuntu 24.04 con escritorio MATE en contenedor
- **[0:17:03]** Usos reales y expectativas: qué no esperar (Docker nativo, 3D, navegación pesada)

## Transcript

[Raw transcript](../raw/termux-everything-you-need-to-know.md)
