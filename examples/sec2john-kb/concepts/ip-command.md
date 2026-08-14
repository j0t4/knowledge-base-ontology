---
type: "concept"
title: "El comando ip"
description: "Utilidad de iproute2 (sucesor de ifconfig) que configura la red hablando directamente con el kernel, de forma temporal."
tags: [red, ip-command, iproute2, kernel]
videos: [network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command]
created: "2026-08-08"
updated: "2026-08-08"
---

# El comando ip

Utilidad de iproute2 (sucesor de ifconfig) que configura la red hablando directamente con el kernel, de forma temporal.

## Related

- [NetworkManager (nmcli)](./networkmanager.md)

## Tools

- [NetworkManager](../entities/tools/networkmanager.md)

## Sources

- [Network configuration in Linux from scratch (NetworkManager, Netplan, systemd, ifupdown, ip command)](../sources/network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command.md) - "[0:22:44] Lo importante de ip es que habla directamente con el kernel de Linux, no está utilizando ningún gestor: nos estamos saltando todos los gestores configurados en la máquina." · "[0:23:50] Si reiniciamos la máquina, esta configuración se pierde, y si el demonio de NetworkManager se reinicia, es posible que esta configuración temporal se vea sustituida."
