---
type: "source"
title: "Almost nobody understands them and they’re actually very simple"
description: "Un socket es el enchufe virtual entre programas: los de internet usan IP+puerto y los de dominio Unix un fichero, y ambos se cazan con ss."
youtube_id: "Q40tbjXzxOk"
url: "https://www.youtube.com/watch?v=Q40tbjXzxOk"
slug: "almost-nobody-understands-them-and-theyre-actually-very-simple"
published: "2026-06-24"
duration: "13:02"
recency_rank: 6
raw: "../raw/almost-nobody-understands-them-and-theyre-actually-very-simple.md"
tags: [sockets, red, unix-domain, tcp, strace]
created: "2026-08-08"
updated: "2026-08-08"
---

# Almost nobody understands them and they’re actually very simple

Explicación de sockets en Linux desde la base: un socket es el enchufe virtual que usan los programas para hablar entre sí (tu navegador con una web, una app con el servidor gráfico X11/Wayland). Dos tipos: sockets de internet (IP + puerto, TCP/UDP) y sockets de dominio Unix (un fichero de tipo socket, más rápidos por no atravesar la pila de red). Herramientas: ss (socket statistics) con flags -tulnp, lsof -i:puerto para la búsqueda inversa, netcat para crear un socket Unix en el acto. Demuestra la vida de un socket de red con strace sobre un servidor Python: socket() -> file descriptor 3, setsockopt, bind(127.0.0.1:8080), listen(1), accept() -> fd 4 por cliente, y cómo /proc/PID/fd lo confirma. Detalle de seguridad: TCP/UDP no entienden de permisos (necesitan firewall), los sockets Unix sí se controlan con permisos de fichero.

## Concepts covered

- [Sockets](../concepts/sockets.md)
- [Sockets de internet](../concepts/internet-sockets.md)
- [Sockets de dominio Unix](../concepts/unix-domain-sockets.md)
- [File descriptors](../concepts/file-descriptors.md)
- [Ciclo de vida de un socket (syscalls)](../concepts/socket-lifecycle-syscalls.md)

## Entities

- [ss (socket statistics)](../entities/tools/ss.md)
- [lsof](../entities/tools/lsof.md)
- [strace](../entities/tools/strace.md)
- [netcat](../entities/tools/netcat.md)

## Key moments

- **[0:00:47]** Dos tipos: sockets de internet (IP+puerto) y sockets de dominio Unix (fichero)
- **[0:01:41]** ss -tulnp: cazar sockets en listening (ollama, kdeconnect, dnsmasq, cups...)
- **[0:04:16]** lsof -i:puerto: búsqueda inversa de qué proceso usa un puerto
- **[0:04:52]** Servidor Python en 127.0.0.1:8080 + curl
- **[0:05:42]** strace: socket() -> fd 3, bind, listen(1), accept() -> fd 4, /proc/PID/fd
- **[0:08:40]** Sockets Unix: ss -xa, netcat -lU para crear uno, permisos de fichero
- **[0:11:07]** strace de un socket Unix: AF_UNIX, bind a fichero, listen
- **[0:12:01]** Seguridad: TCP/UDP no entienden de permisos; los Unix sockets sí

## Transcript

[Raw transcript](../raw/almost-nobody-understands-them-and-theyre-actually-very-simple.md)
