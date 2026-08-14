---
type: "source"
title: "GNOME 50 is here"
description: "GNOME 50 es un cambio de paradigma: Mutter se convierte en compositor Wayland puro (X11 obsoleto), el sandboxing con Glycin protege de imágenes y PDFs maliciosos, y llegan VRR, escalado fraccional, HDR y color de acento nativo."
youtube_id: "paUeccIAT-I"
url: "https://www.youtube.com/watch?v=paUeccIAT-I"
slug: "gnome-50-is-here"
published: "2026-03-18"
duration: "13:27"
recency_rank: 18
raw: "../raw/gnome-50-is-here.md"
tags: [gnome, wayland, mutter, sandboxing, systemd-homed, hdr]
created: "2026-08-08"
updated: "2026-08-08"
---

# GNOME 50 is here

Tour técnico de GNOME 50 recién liberado, demostrado en Fedora 44 beta y GNOME OS. Explica la transición X11 (casi 40 años, intermediario complejo) a Wayland (apps hablan con el compositor, más rápido y seguro). Mutter, el compositor de GNOME, elimina todo el soporte de sesiones X11 y se convierte en compositor Wayland puro (verificado con XDG_SESSION_TYPE y logind). Sandboxing: Glycin, biblioteca de cargadores de imágenes que separa la decodificación del resto del sistema con Bubblewrap (también usado por Flatpak), escrito en Rust (librería gtk4-gi-image-rs); protege al visor Loupe y a Papers para PDFs. VRR (tasa de refresco variable) y escalado fraccional 125/150% para nítidez. systemd-homed: home del usuario como volumen cifrado LUKS2 (demo completa con homectl, cifrado en reposo e invisible a root). Novedades finales: color de acento nativo (variables de color en el motor gráfico), HDR (10 bits, protocolo de gestión de color de Wayland, mínimo 400 nits), Showtime (nuevo reproductor GTK4 con aceleración por hardware), y búsqueda indexada más potente. Conclusión: prescinde de tecnologías de hace 30 años y abraza hardware nuevo.

## Concepts covered

- [Mutter como compositor Wayland puro](../concepts/mutter-wayland-puro.md)
- [Glycin y el sandboxing de imágenes](../concepts/glycin-sandboxing.md)
- [VRR y escalado fraccional](../concepts/vrr-escalado.md)
- [systemd-homed](../concepts/systemd-homed.md)
- [HDR y color de acento en Wayland](../concepts/hdr-en-wayland.md)

## Entities

- [GNOME 50](../entities/tools/gnome-50.md)
- [Mutter](../entities/tools/mutter.md)
- [Glycin](../entities/tools/glycin.md)
- [GNOME OS](../entities/tools/gnome-os.md)
- [Bubblewrap](../entities/tools/bubblewrap.md)

## Key moments

- **[0:00:49]** X11 vs Wayland: intermediario complejo de casi 40 años vs compositor directo y seguro
- **[0:01:45]** Mutter se limpia: compositor Wayland puro, sin soporte de sesiones X11 (verificado con XDG_SESSION_TYPE y logind)
- **[0:02:51]** Glycin + Bubblewrap: sandboxing de decodificación de imágenes, en Rust
- **[0:04:41]** Papers también sandboxiza PDFs peligrosos
- **[0:05:02]** VRR y escalado fraccional 125/150%
- **[0:06:41]** systemd-homed: home como volumen cifrado LUKS2; demo completa, cifrado en reposo e invisible a root
- **[0:10:09]** Color de acento nativo con variables de color
- **[0:11:18]** HDR: 10 bits, 400 nits mínimos, requiere Wayland; Showtime y búsqueda indexada

## Transcript

[Raw transcript](../raw/gnome-50-is-here.md)
