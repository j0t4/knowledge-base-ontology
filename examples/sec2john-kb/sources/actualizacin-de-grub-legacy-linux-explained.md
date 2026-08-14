---
type: "source"
title: "Actualización de GRUB Legacy - Linux Explained"
description: "Sketch sobre cómo migrar de GRUB Legacy (0.97) a GRUB2 en un sistema BIOS de forma segura: backup de /boot, instalar GRUB2 sin eliminar Legacy y conectar ambos menús mediante chainload hasta validar, y luego persistir GRUB2."
youtube_id: "muuV3Ue0Vqs"
url: "https://www.youtube.com/watch?v=muuV3Ue0Vqs"
slug: "actualizacin-de-grub-legacy-linux-explained"
published: "2025-04-01"
duration: "3:56"
recency_rank: 40
raw: "../raw/actualizacin-de-grub-legacy-linux-explained.md"
tags: [grub, grub-legacy, actualizacion, chainload, bios, boot]
created: "2026-08-08"
updated: "2026-08-08"
---

# Actualización de GRUB Legacy - Linux Explained

En clave de humor: el sistema tiene GRUB Legacy en su versión 0.97 de 2005 y decide actualizarlo por razones de seguridad, mantenimiento, compatibilidad con sistemas de ficheros y detección de otros sistemas operativos. Procedimiento en un sistema BIOS: (1) hacer un backup del directorio /boot; (2) instalar GRUB2 encima sin eliminar GRUB Legacy; (3) conectar el menú de GRUB Legacy con el de GRUB2 mediante chainload — el menú antiguo apunta al nuevo; (4) reiniciar y validar que todo funciona; (5) retirar el chainload y persistir GRUB2 como gestor definitivo. El sketch personifica a GRUB, que se resiste a la actualización y acaba viendo su versión mejorada.

## Concepts covered

- [GRUB Legacy](../concepts/grub-legacy.md)
- [Chainload entre gestores de arranque](../concepts/chainload.md)

## Entities

- [GRUB](../entities/tools/grub.md)

## Key moments

- **[0:00:00]** GRUB Legacy 0.97 de 2005; razones para actualizar: seguridad, mantenimiento, compatibilidad
- **[0:02:15]** Backup de /boot y pasos de la migración
- **[0:02:34]** Instalar GRUB2 sin eliminar Legacy y conectar menús con chainload
- **[0:03:05]** Reinicio y validación; el menú antiguo apunta al nuevo
- **[0:03:24]** Retirar el chainload y persistir GRUB2

## Transcript

[Raw transcript](../raw/actualizacin-de-grub-legacy-linux-explained.md)
