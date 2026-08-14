---
type: "source"
title: "Network configuration in Linux from scratch (NetworkManager, Netplan, systemd, ifupdown, ip command)"
description: "Guía de los tres gestores de red de Linux más ifupdown, Netplan y el comando ip: cómo identificar cuál usa tu distribución, dónde están sus ficheros de configuración y cómo pasar de IP dinámica (DHCP) a estática en cada uno."
youtube_id: "liR6BeQgF20"
url: "https://www.youtube.com/watch?v=liR6BeQgF20"
slug: "network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command"
published: "2025-11-13"
duration: "25:44"
recency_rank: 32
raw: "../raw/network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command.md"
tags: [red, networkmanager, netplan, systemd-networkd, ifupdown, ip-command, dhcp, configuracion]
created: "2026-08-08"
updated: "2026-08-08"
---

# Network configuration in Linux from scratch (NetworkManager, Netplan, systemd, ifupdown, ip command)

Repaso completo de la configuración de red en Linux. Dos tipos de configuración: estática (defines IP, gateway y máscara a mano) y dinámica (DHCP, normalmente el router). Y dos alcances: temporal (comando ip, que habla directo con el kernel saltándose los gestores y se pierde al reiniciar) y persistente (ficheros). Gestores: (1) ifupdown, el clásico de Debian/WSL/servidores minimalistas — fichero /etc/network/interfaces, directivas auto e iface con address/netmask/gateway/dns-nameservers, se aplica con systemctl restart networking; sin demonio en background, limitado, con ifupdown2 para casos complejos (VLAN, bridges). (2) NetworkManager (NM), gestor dinámico de Red Hat — ficheros en /etc/NetworkManager y estado en memoria visible en /run/NetworkManager; se configura con nmcli (connection add, modify, up/down, delete), nunca tocando ficheros a mano porque el demonio los sobrescribe; API D-Bus que alimenta el icono del escritorio. (3) systemd-networkd, el demonio de systemd — sin D-Bus, pensado para servidores/contenedores/embebido; ficheros numerados en /etc/systemd/network, se aplica reiniciando el servicio. (4) Netplan, capa intermedia de Canonical (no un gestor) — YAML en /etc/netplan/*.yaml numerados, con un renderer detrás (NetworkManager en desktop 17.10+, systemd-networkd en server 17.04+); flujo netplan try / generate / apply. Método para descubrir el gestor de un sistema desconocido: mirar /etc/network/interfaces, luego /etc/netplan, luego systemctl status networkmanager vs systemd-networkd. Comando ip (suite iproute2, sucesor de ifconfig): ip addr, ip link, cambios temporales que el demonio puede pisar.

## Concepts covered

- [ifupdown](../concepts/ifupdown.md)
- [NetworkManager (nmcli)](../concepts/networkmanager.md)
- [systemd-networkd](../concepts/systemd-networkd.md)
- [Netplan](../concepts/netplan.md)
- [El comando ip](../concepts/ip-command.md)
- [DHCP: IP dinámica](../concepts/dhcp.md)
- [D-Bus](../concepts/dbus.md)

## Entities

- [NetworkManager](../entities/tools/networkmanager.md)
- [Canonical](../entities/organizations/canonical.md)
- [systemd](../entities/tools/systemd.md)

## Key moments

- **[0:00:15]** Conceptos: estática vs DHCP; temporal vs persistente
- **[0:01:28]** Los tres gestores + Netplan: ifupdown, NetworkManager, systemd-networkd y la capa Netplan
- **[0:02:05]** ifupdown: /etc/network/interfaces, auto e iface, restart del servicio networking
- **[0:06:21]** NetworkManager: /etc/NetworkManager, estado en /run, configuración con nmcli
- **[0:12:44]** systemd-networkd: ficheros numerados en /etc/systemd/network, reinicio del servicio
- **[0:14:59]** Netplan: YAML en /etc/netplan, renderer NetworkManager o systemd-networkd, netplan try/generate/apply
- **[0:20:03]** Cómo descubrir el gestor de un sistema desconocido
- **[0:22:23]** El comando ip: habla con el kernel, configuraciones temporales que se pierden

## Transcript

[Raw transcript](../raw/network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command.md)
