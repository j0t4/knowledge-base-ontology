---
type: "concept"
title: "Comportamiento de bash ante las señales"
description: "Bash ignora SIGTERM y SIGQUIT, maneja SIGINT (sale de bucles), sale con SIGHUP y reenvía señales a sus jobs."
tags: [bash, señales, jobs]
videos: [bash-32-seales-signals]
created: "2026-08-08"
updated: "2026-08-08"
---

# Comportamiento de bash ante las señales

Bash ignora SIGTERM y SIGQUIT, maneja SIGINT (sale de bucles), sale con SIGHUP y reenvía señales a sus jobs.

## Related

- [Señales de Linux](./senales-linux.md)

## Sources

- [#! Bash 32 - Señales (Signals)](../sources/bash-32-seales-signals.md) - "[0:02:43] Bash, como cualquier programa, define su comportamiento ante señales a su manera: una shell ignora SIGTERM, también ignora SIGQUIT; SIGINT se captura y se maneja, saldría de cualquier loop en curso; por defecto sale al recibir SIGHUP, y..."
