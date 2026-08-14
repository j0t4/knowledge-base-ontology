---
type: "concept"
title: "Targets de systemd"
description: "Objetivos que representan modos del sistema (texto, gráfico, multiusuario) hacia los que systemd orquesta los servicios."
tags: [systemd, targets, arranque]
videos: [this-happens-when-you-start-linux-from-the-power-button-to-the-login]
created: "2026-08-08"
updated: "2026-08-08"
---

# Targets de systemd

Objetivos que representan modos del sistema (texto, gráfico, multiusuario) hacia los que systemd orquesta los servicios.

## Related

- [Init (PID 1)](./init.md)

## Sources

- [This happens when you start Linux (from the power button to the login)](../sources/this-happens-when-you-start-linux-from-the-power-button-to-the-login.md) - "[0:08:30] Systemd trabaja con una serie de objetivos llamados targets: un target representa un modo del sistema, modo texto, modo gráfico, modo multiusuario." · "[0:09:09] Con systemctl list-units --type target vemos el listado de las unidades que se ejecutan para alcanzar ese target."
