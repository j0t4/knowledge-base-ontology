---
type: "concept"
title: "Árbol de procesos y adopción de huérfanos"
description: "Todos los procesos descienden de init en un árbol; cuando un proceso muere, sus hijos huérfanos son adoptados por init."
tags: [procesos, pid, arbol]
videos: [init-in-linux-everything-about-the-first-process-in-the-system]
created: "2026-08-08"
updated: "2026-08-08"
---

# Árbol de procesos y adopción de huérfanos

Todos los procesos descienden de init en un árbol; cuando un proceso muere, sus hijos huérfanos son adoptados por init.

## Related

- [Init (PID 1)](./init.md)

## Tools

- [systemd](../entities/tools/systemd.md)

## Sources

- [INIT in Linux: Everything about the first process in the system](../sources/init-in-linux-everything-about-the-first-process-in-the-system.md) - "[0:06:15] Cuando un proceso muere y deja hijos huérfanos, esos huérfanos son adoptados por init, que pasa a ser su nuevo padre." · "[0:09:30] Con pstree -p vemos el árbol completo de procesos, y en la cima de ese árbol está siempre init con el PID 1."
