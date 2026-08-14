---
type: "source"
title: "Unchanging distros: Are they for you? (with proofs)"
description: "Las distros inmutables (demostrado en Bazzite) no son una jaula: la inmutabilidad es un paradigma de arquitectura de sistema de archivos donde /usr es de solo lectura y el sistema se actualiza por imágenes atómicas (OSTree) en lugar de parches."
youtube_id: "gU6ezBnbkbY"
url: "https://www.youtube.com/watch?v=gU6ezBnbkbY"
slug: "unchanging-distros-are-they-for-you-with-proofs"
published: "2026-03-26"
duration: "16:44"
recency_rank: 17
raw: "../raw/unchanging-distros-are-they-for-you-with-proofs.md"
tags: [distros-inmutables, ostree, bazzite, flatpak, distrobox, btrfs]
created: "2026-08-08"
updated: "2026-08-08"
---

# Unchanging distros: Are they for you? (with proofs)

Explicación con pruebas en vivo de las distribuciones Linux inmutables usando Bazzite (distro gaming basada en Fedora). Conceptos: inmutabilidad = arquitectura del sistema de archivos, no rigidez total; /usr montado como solo lectura (demostrado con mount | grep y rm -rf /usr/bin fallando); qué sí es mutable (/home, /etc). Mecanismos de actualización: OSTree (el 'Git del sistema operativo', imágenes completas firmadas, deployments activo + respaldo), openSUSE (snapshots Btrfs), SteamOS/Android (particiones A/B), NixOS (declarativo). En Bazzite: rpm-ostree status, layering de paquetes (htop requiere reinicio), 3-way merge para /etc (modificados, añadidos, diff de /etc/passwd), actualizaciones atómicas sin estado intermedio. Aplicaciones con Flatpak (sandbox, no tocan /usr), desarrollo con Distrobox (contenedor Debian mutable dentro del host inmutable). Por qué Valve usa inmutabilidad en Steam Deck y los móviles también. Pros: estabilidad, fiabilidad, rollbacks nativos, limpieza. Contras: reinicios para cambios, más disco, curva de aprendizaje, menos flexibilidad para hacks del kernel. Perfiles: para quien quiere que funcione; contraindicado para quien modifica el sistema a menudo o compila drivers/kernels.

## Concepts covered

- [Inmutabilidad como paradigma](../concepts/inmutabilidad.md)
- [OSTree](../concepts/ostree.md)
- [Actualizaciones atómicas](../concepts/actualizaciones-atomicas.md)
- [3-way merge de /etc](../concepts/three-way-merge.md)
- [Particiones A/B](../concepts/particiones-ab.md)
- [Distrobox](../concepts/distrobox.md)

## Entities

- [Bazzite](../entities/organizations/bazzite.md)
- [Flatpak](../entities/tools/flatpak.md)
- [rpm-ostree](../entities/tools/rpm-ostree.md)
- [Steam Deck](../entities/tools/steam-deck.md)

## Key moments

- **[0:00:46]** Inmutabilidad = arquitectura del sistema de archivos; /usr como solo lectura
- **[0:01:42]** Demostración: mount muestra read-only en /; rm -rf /usr/bin falla
- **[0:03:29]** Mecanismos de actualización: OSTree, snapshots Btrfs (openSUSE), particiones A/B (SteamOS/Android), NixOS declarativo
- **[0:05:14]** rpm-ostree status: deployments activo y de respaldo; instalar htop crea un nuevo deployment
- **[0:06:25]** 3-way merge de /etc: archivos modificados (M) y añadidos (A); diff de /etc/passwd
- **[0:08:47]** Actualizaciones atómicas: nunca estado intermedio; rollback en el gestor de arranque
- **[0:10:48]** Aplicaciones con Flatpak en sandbox; desarrollo con Distrobox (Debian dentro de Bazzite)
- **[0:13:25]** Por qué Valve y los móviles usan este modelo; pros y contras; perfiles de usuario

## Transcript

[Raw transcript](../raw/unchanging-distros-are-they-for-you-with-proofs.md)
