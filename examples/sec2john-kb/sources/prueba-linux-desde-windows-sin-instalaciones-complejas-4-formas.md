---
type: "source"
title: "Prueba Linux desde Windows sin instalaciones complejas (4 formas)"
description: "Cuatro formas de probar Linux desde Windows sin instalar nada complejo, de menor a mayor complejidad: WSL2 (kernel Linux real dentro de Windows), servicios online con consola por SSH (sdf.org + PuTTY), virtualización con VirtualBox o VMware y una ISO, y Cygwin."
youtube_id: "U03uLTjbJWU"
url: "https://www.youtube.com/watch?v=U03uLTjbJWU"
slug: "prueba-linux-desde-windows-sin-instalaciones-complejas-4-formas"
published: "2024-11-21"
duration: "6:16"
recency_rank: 79
raw: "../raw/prueba-linux-desde-windows-sin-instalaciones-complejas-4-formas.md"
tags: [windows, wsl, linux, virtualizacion, cygwin, ssh, putty]
created: "2026-08-08"
updated: "2026-08-08"
---

# Prueba Linux desde Windows sin instalaciones complejas (4 formas)

Tutorial sobre cómo probar la consola de Linux estando en Windows, sin instalar un Linux desde cero ni un dual boot, ordenado de menor a mayor complejidad de instalación. Forma 1: Windows Subsystem for Linux o WSL2 (Windows 10/11): la versión 1 era una capa de Windows que interpretaba llamadas de Linux en el kernel de Windows, pero la versión 2 es un auténtico kernel de Linux dentro de Windows. Requisitos: Windows 10 versión 2004, build 19041 o superior (se comprueba en configuración/sistema/acerca de). Instalación: activar características de Windows, marcar 'Subsistema de Linux para Windows', reiniciar si pide, y desde la Windows Store instalar la distribución (Kali Linux para ciberseguridad, Ubuntu, Debian...); un wizard pide usuario y contraseña. Ventajas: ocupa menos memoria que una virtualización, inicia superrápido y se integra mejor con Windows; hay carpetas compartidas con el anfitrión. Forma 2: servicios online que dan acceso a una consola por SSH, como sdf.org (recomendado por la guía BashGuide de Bash Academy): registrarse, recibir instrucciones por correo, y conectarse con un cliente SSH como PuTTY (o MobaXterm); con restricciones de seguridad para operaciones privilegiadas. Forma 3: virtualización: instalar un hipervisor (VirtualBox o VMware) que distribuye el hardware del anfitrión entre máquinas virtuales; crear una máquina virtual de tipo Linux enlazando una ISO descargada de la distribución; la instalación se hace en un espacio virtual, no en el disco real. Forma 4: Cygwin: colección vasta de utilidades GNU y software de código abierto que instala en Windows los directorios básicos de Linux (bin, usr, home) con su propio shell (mintty); la instalación de utilidades es algo especial, quizá no es la experiencia completa, pero es otra consola minimalista. Recomendación: para trastear, las dos primeras opciones; para más profundidad con interfaz gráfica y varias máquinas, la virtualización.

## Concepts covered

- [WSL2 (Windows Subsystem for Linux)](../concepts/wsl2.md)
- [Virtualización con hipervisor](../concepts/virtualizacion.md)
- [Cygwin](../concepts/cygwin.md)
- [Consola Linux online por SSH](../concepts/consola-ssh-remota.md)

## Entities

- [Windows Subsystem for Linux (WSL)](../entities/tools/wsl.md)
- [VirtualBox](../entities/tools/virtualbox.md)
- [PuTTY](../entities/tools/putty.md)

## Key moments

- **[0:00:14]** Forma 1: WSL2 — kernel de Linux real dentro de Windows
- **[0:00:48]** Instalación de WSL: activar características de Windows y distribución desde la Store
- **[0:02:04]** Forma 2: servicios online con consola SSH (sdf.org) y PuTTY
- **[0:03:11]** Forma 3: virtualización con VirtualBox o VMware + ISO
- **[0:05:04]** Forma 4: Cygwin y su shell mintty
- **[0:05:38]** Recomendación: WSL/online para trastear, virtualización para profundidad

## Transcript

[Raw transcript](../raw/prueba-linux-desde-windows-sin-instalaciones-complejas-4-formas.md)
