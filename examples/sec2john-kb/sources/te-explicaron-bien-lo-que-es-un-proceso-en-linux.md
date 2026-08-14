---
type: "source"
title: "¿Te explicaron bien lo que es un proceso en Linux?"
description: "Un proceso es un programa en acción: nace por fork+exec, se comunica con el kernel solo por syscalls, y strace permite hacerle una autopsia completa."
youtube_id: "QWt2cgxQ_jg"
url: "https://www.youtube.com/watch?v=QWt2cgxQ_jg"
slug: "te-explicaron-bien-lo-que-es-un-proceso-en-linux"
published: "2026-06-18"
duration: "13:00"
recency_rank: 7
raw: "../raw/te-explicaron-bien-lo-que-es-un-proceso-en-linux.md"
tags: [procesos, kernel, syscalls, fork, strace]
created: "2026-08-08"
updated: "2026-08-08"
---

# ¿Te explicaron bien lo que es un proceso en Linux?

Análisis profundo de los procesos Linux: un programa es código estático (una receta en la estantería), un proceso es ese programa en ejecución (la receta siendo realizada por el kernel como ejecutor). Tipos de programas: scripts (interpretados), binarios (compilados a lenguaje máquina) y bytecode (JVM). Ciclo de vida: PID 1 (init/systemd) como ancestro de todo; fork (el kernel clona al padre con un PID nuevo), execve (el hijo carga el código del nuevo programa), wait (el padre espera; sin ello hay zombies), exit (el hijo termina y se liberan recursos). Alternativas: clone (elige qué compartir), vfork (sin copia de memoria, sistemas embebidos), posix_spawn (la forma moderna eficiente), kernel threads (los crea el kernel y nunca hacen exec). Autopsia en directo con strace: ejecutar whoami muestra execve con el entorno (63 vars), mmap para memoria, carga de librerías dinámicas desde /lib, openat+read de /etc/passwd para saber el nombre, write y exit_group(0). Un script bash se diferencia porque el kernel ejecuta /bin/bash, que interpreta el script y clona procesos para cada comando (SIGCHLD al padre).

## Concepts covered

- [Proceso](../concepts/process.md)
- [fork → exec → wait → exit](../concepts/fork-exec-wait-exit.md)
- [System calls (syscalls)](../concepts/system-calls.md)
- [Tipos de programas](../concepts/program-types.md)
- [Variantes de creación de procesos](../concepts/process-creation-variants.md)
- [PID 1 (init / systemd)](../concepts/pid-1-init.md)

## Entities

- [strace](../entities/tools/strace.md)

## Key moments

- **[0:00:32]** Proceso = programa en acción; analogía receta/cocinero, partitura/músico
- **[0:01:46]** Tipos de programas: scripts (intérprete), binarios (compilados), bytecode (JVM)
- **[0:03:26]** PID 1: init/systemd, ancestro de todos los procesos
- **[0:04:36]** fork: el kernel clona al padre con nuevo PID; execve: el hijo carga otro programa
- **[0:05:08]** wait y exit; procesos zombie si nadie reclama la salida
- **[0:05:39]** Por qué fork primero: herencia de fds, variables de entorno, conexiones
- **[0:05:56]** Alternativas: clone, vfork, posix_spawn, kernel threads
- **[0:07:09]** Autopsia con strace: execve, entorno, mmap, librerías, /etc/passwd, write, exit
- **[0:10:49]** Un script bash: el kernel ejecuta /bin/bash, que clona procesos (SIGCHLD)

## Transcript

[Raw transcript](../raw/te-explicaron-bien-lo-que-es-un-proceso-en-linux.md)
