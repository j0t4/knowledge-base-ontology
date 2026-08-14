---
type: "source"
title: "I’m Using a 2018 Phone with Local AI That Sends Me Notifications"
description: "Un móvil de 2018 con Termux y una IA local (Qwen 0.5B vía Ollama) puede ser un miniservidor autónomo que resume feeds RSS y te notifica por ntfy cada mañana."
youtube_id: "9-kGKQeMba8"
url: "https://www.youtube.com/watch?v=9-kGKQeMba8"
slug: "im-using-a-2018-phone-with-local-ai-that-sends-me-notifications"
published: "2026-07-15"
duration: "20:34"
recency_rank: 4
raw: "../raw/im-using-a-2018-phone-with-local-ai-that-sends-me-notifications.md"
tags: [termux, llm-local, ollama, rss, automatizacion, ntfy]
created: "2026-08-08"
updated: "2026-08-08"
---

# I’m Using a 2018 Phone with Local AI That Sends Me Notifications

Tutorial completo para revivir un teléfono antiguo como miniservidor casero: hard reset, conexión por ADB + scrcpy (control remoto con ratón y teclado), instalación de Termux desde F-Droid (nunca Play Store), acceso SSH por el puerto 8022, wakelock para evitar que Android congele el proceso, instalación de Ollama con un modelo adecuado a 4GB de RAM (Qwen 2.5 0.5B, 390MB en disco; el 1.5B ya va justo), y un script Python orquestador (agente.py) que parsea feeds RSS, limpia el HTML, pregunta a la IA local por tags técnicos y envía los resultados a una sala ntfy en el móvil personal. Cierra con termux-job-scheduler (equivalente a cron) para ejecutarlo cada 24h y con ideas de extensión: monitorización de servidores, honeypot, domótica, y el camino inverso de ntfy como control remoto.

## Concepts covered

- [IA local en hardware limitado](../concepts/local-llm-on-old-hardware.md)
- [Automatización con feeds RSS](../concepts/rss-feed-automation.md)
- [Móvil antiguo como servidor casero](../concepts/old-phone-as-home-server.md)

## Entities

- [Termux](../entities/tools/termux.md)
- [Ollama](../entities/tools/ollama.md)
- [Qwen (Alibaba)](../entities/organizations/qwen.md)
- [ntfy](../entities/tools/ntfy.md)
- [scrcpy](../entities/tools/scrcpy.md)
- [ADB (Android Debug Bridge)](../entities/tools/adb.md)
- [Termux:Job Scheduler](../entities/tools/termux-job-scheduler.md)
- [F-Droid](../entities/organizations/f-droid.md)

## Key moments

- **[0:02:49]** Hard reset del Xiaomi Mi A2 lite (2018, 4GB RAM, 8 cores)
- **[0:03:38]** ADB + scrcpy: pantalla y control del móvil desde Linux
- **[0:05:34]** ADB over TCP/IP: el móvil no necesita cable
- **[0:06:13]** Instalar Termux desde F-Droid, nunca Play Store
- **[0:09:30]** Ollama + Qwen 2.5 0.5B: 390MB, <1GB RAM, resume textos
- **[0:12:53]** agente.py: feeds RSS -> limpiar HTML -> prompt a la IA -> ntfy
- **[0:15:37]** ntfy: notificaciones gratis por POST a una sala
- **[0:17:50]** termux-job-scheduler: ejecutar cada 24 horas

## Transcript

[Raw transcript](../raw/im-using-a-2018-phone-with-local-ai-that-sends-me-notifications.md)
