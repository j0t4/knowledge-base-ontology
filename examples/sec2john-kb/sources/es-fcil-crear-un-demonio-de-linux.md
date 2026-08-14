---
type: "source"
title: "¿Es fácil crear un demonio de Linux?"
description: "Ejecutar un script en background no lo convierte en demonio: un demonio real debe ejecutarse en background, independizarse de la sesión (disown), tener el directorio raíz como cwd y redirigir stdin/stdout/stderr a /dev/null."
youtube_id: "xrKdOdZuClk"
url: "https://www.youtube.com/watch?v=xrKdOdZuClk"
slug: "es-fcil-crear-un-demonio-de-linux"
published: "2025-09-18"
duration: "3:00"
recency_rank: 34
raw: "../raw/es-fcil-crear-un-demonio-de-linux.md"
tags: [demonio, daemon, procesos, disown, background, proc, init]
created: "2026-08-08"
updated: "2026-08-08"
---

# ¿Es fácil crear un demonio de Linux?

Demostración práctica de qué hace falta para que un proceso sea un demonio de verdad. Ejecutar un script infinito en background (&) desde una consola no lo independiza: al cerrar la terminal (exit) el proceso muere, porque seguía controlado por esa shell. Con disown el proceso se desliga de la consola y pasa a ser adoptado por init (PID 1) cuando la shell muere. Pero según la definición técnica de demonio quedan requisitos: (1) ejecutarse como tarea de background — hecho; (2) independizarse de la sesión actual, de su TTY o PTS — hecho con disown; (3) el directorio de trabajo (cwd) debe ser la raíz — comprobable en /proc/PID/cwd, y en el ejemplo sigue apuntando al directorio del script, no a /; (4) redireccionar los file descriptors 0, 1 y 2 a /dev/null — visible en /proc/PID/fd, donde solo el 1 fue redirigido. Se usan /proc y ps -lp para inspeccionar el proceso. Conclusión: no es tan sencillo; faltan pasos (chdir a /, redirigir los tres descriptores) que un demonizador como daemon() implementa.

## Concepts covered

- [Demonio (daemon)](../concepts/demonio.md)
- [disown: desligar un proceso de la consola](../concepts/disown.md)
- [Adopción de huérfanos por init](../concepts/adopcion-init.md)
- [Directorio por PID](../concepts/proc-pid.md)

## Entities


## Key moments

- **[0:00:00]** Mito: ejecutar en background y cerrar la terminal no crea un demonio
- **[0:00:35]** El proceso en background muere al cerrar la shell; ps -lp para verlo
- **[0:00:50]** disown desliga el proceso de la consola; pasa al amparo de init
- **[0:01:47]** Requisitos según Wikipedia: background, independencia de sesión, cwd = raíz, fd 0/1/2 a /dev/null
- **[0:02:04]** Inspeccionar /proc/PID/cwd y /proc/PID/fd para comprobar los requisitos

## Transcript

[Raw transcript](../raw/es-fcil-crear-un-demonio-de-linux.md)
