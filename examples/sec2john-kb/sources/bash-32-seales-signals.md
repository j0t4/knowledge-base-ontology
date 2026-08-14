---
type: "source"
title: "#! Bash 32 - Señales (Signals)"
description: "Las señales de Linux: interrupciones enviadas a los programas para indicar que algo importante ha ocurrido fuera del flujo normal; señales típicas (SIGINT, SIGKILL, SIGTERM...), envío con kill y captura con trap, y el comportamiento particular de bash ante cada una."
youtube_id: "6qq5nk-MXc8"
url: "https://www.youtube.com/watch?v=6qq5nk-MXc8"
slug: "bash-32-seales-signals"
published: "2025-02-05"
duration: "3:07"
recency_rank: 60
raw: "../raw/bash-32-seales-signals.md"
tags: [bash, señales, signals, kill, trap, sigint, sigkill, sigterm]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 32 - Señales (Signals)

Clase sobre señales de Linux. Una señal es una interrupción enviada a los programas para indicar que algo importante fuera del flujo normal acaba de ocurrir. Hay un listado limitado que se puede ver con kill -l o trap -l, los dos comandos esenciales para el tratamiento de señales. Señales famosas y útiles: SIGINT (señal 2, interrupción controlada por el usuario, Ctrl+C), SIGQUIT (señal 3, Ctrl+\), SIGFPE (señal 8, operación aritmética no permitida, división por cero), SIGKILL (señal 9, la típica de matar un proceso, ningún proceso puede escapar), SIGALRM (señal 14, usada por los timers), SIGTERM (señal 15, la versión suave de kill, se puede capturar para realizar acciones antes de terminar), SIGHUP (señal 1, procesos colgados). No todos los programas reaccionan igual: cada señal tiene un comportamiento por defecto si el programador no especifica uno propio; se puede hacer que el programa ejecute una rutina antes de cerrarse (p.ej. limpiar ficheros temporales). Envío: kill -señal PID (con número o nombre). Captura: trap 'acción' señal. Bash define su comportamiento a su manera: una shell ignora SIGTERM, también ignora SIGQUIT; SIGINT se captura y se maneja (saldría de cualquier loop en curso); por defecto sale al recibir SIGHUP; una shell interactiva reenvía SIGHUP a todos los jobs corriendo o parados, y los parados reciben SIGCONT...

## Concepts covered

- [Señales de Linux](../concepts/senales-linux.md)
- [Señales típicas](../concepts/senales-tipicas.md)
- [kill y trap](../concepts/trap.md)
- [Comportamiento de bash ante las señales](../concepts/bash-senales.md)

## Entities


## Key moments

- **[0:00:38]** Qué es una señal; listado con kill -l o trap -l
- **[0:01:08]** Señales típicas: SIGHUP, SIGINT (Ctrl+C), SIGQUIT, SIGFPE, SIGKILL, SIGALRM, SIGTERM
- **[0:01:57]** Comportamiento por defecto vs rutina propia del programador (limpiar temporales)
- **[0:02:14]** Envío con kill -señal PID y captura con trap
- **[0:02:43]** Comportamiento de bash: ignora SIGTERM y SIGQUIT, maneja SIGINT, SIGHUP y los jobs

## Transcript

[Raw transcript](../raw/bash-32-seales-signals.md)
