---
type: "source"
title: "I lend my hands to AI to create this Linux Distro"
description: "Con un prompt que fija límites y un flujo de trabajo iterativo, una IA puede actuar como arquitecto de una distro Linux completa: Axiom Linux, basada en Arch, con Hyprland y enfoque deep work."
youtube_id: "nDfc5L7Kybc"
url: "https://www.youtube.com/watch?v=nDfc5L7Kybc"
slug: "i-lend-my-hands-to-ai-to-create-this-linux-distro"
published: "2026-05-27"
duration: "20:00"
recency_rank: 9
raw: "../raw/i-lend-my-hands-to-ai-to-create-this-linux-distro.md"
tags: [distros, arch, hyprland, ia, archiso, deep-work]
created: "2026-08-08"
updated: "2026-08-08"
---

# I lend my hands to AI to create this Linux Distro

Experimento: la IA (Gemini) es la arquitecta y el autor sus manos para construir una distro completa, Axiom Linux, desde cero con Archiso. El prompt inicial fija el marco: público objetivo, factor diferencial, filosofía, nombre/logo, interfaz, software base, y la base (Arch). La IA entrega un blueprint: distro de trabajo profundo (deep work) para programadores, minimalista, centrada en teclado, con Hyprland (Wayland tiling), Waybar, Rofi, Kitty, Yazi, Neovim, Firefox modificado y un pomodoro en la barra. Construcción real: bootstrap de Arch, systemd-nspawn para el contenedor de build, pacman-key, clonar y mutar el perfil de Archiso, incluir paquetes, generar logo/wallpaper con IA, configurar Hiperland, waybar y el script pomodoro, y compilar la ISO con mkarchiso. Prueba en QEMU/KVM. Después cuestiona a la IA: por qué Arch (rolling release, control total, AUR), estabilidad (mito; snapshots BTRFS + downgrade), vs Flatpak (prefiere integración nativa), y el valor diferencial (orquestación, no herramientas: 'la diferencia no está en las herramientas, está en la orquestación').

## Concepts covered

- [IA como arquitecto, humano como manos](../concepts/ai-as-architect.md)
- [Distro de trabajo profundo (deep work)](../concepts/deep-work-distro.md)
- [Gestores de ventanas en mosaico](../concepts/tiling-window-manager.md)
- [Estabilidad en rolling release](../concepts/rolling-release-stability.md)
- [Integración nativa vs Flatpak](../concepts/native-vs-flatpak.md)
- [Técnica Pomodoro](../concepts/pomodoro-technique.md)

## Entities

- [Arch Linux](../entities/organizations/arch-linux.md)
- [Archiso](../entities/tools/archiso.md)
- [Hyprland](../entities/tools/hyprland.md)
- [Waybar](../entities/tools/waybar.md)
- [systemd-nspawn](../entities/tools/systemd-nspawn.md)
- [AUR (Arch User Repository)](../entities/tools/aur.md)
- [BTRFS](../entities/tools/btrfs.md)
- [Google Gemini](../entities/organizations/gemini.md)
- [QEMU/KVM](../entities/tools/qemu.md)

## Key moments

- **[0:00:47]** El prompt: IA como arquitecto, humano como manos; 6 decisiones obligatorias
- **[0:02:43]** Blueprint de Axiom Linux: deep work, Arch base, Hyprland, Waybar, pomodoro
- **[0:04:28]** Fase 1-3: bootstrap Arch, systemd-nspawn, pacman-key, clonar perfil Archiso
- **[0:07:49]** Incluir el inventario de paquetes y generar logo/wallpaper con IA
- **[0:09:34]** Configurar Hyprland, Waybar, bindings y el script pomodoro
- **[0:11:29]** mkarchiso: compilar la ISO (2GB)
- **[0:12:46]** Probar Axiom en QEMU/KVM: escritorio, pomodoro, yazi, super+teclas
- **[0:16:13]** Debate con la IA: por qué Arch, estabilidad vs rolling, AUR, Flatpak, valor diferencial

## Transcript

[Raw transcript](../raw/i-lend-my-hands-to-ai-to-create-this-linux-distro.md)
