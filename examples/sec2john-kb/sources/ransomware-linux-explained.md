---
type: "source"
title: "Ransomware - Linux Explained"
description: "Sketch que explica cómo funciona un ransomware en Linux (LockBit 2.0): cifrado simétrico AES-256 de los datos de usuario, cifrado de esa clave con RSA asimétrica embebida, nota de rescate con llave cifrada, doble extorsión y la defensa real: copias de seguridad."
youtube_id: "VnrRdrvb3wM"
url: "https://www.youtube.com/watch?v=VnrRdrvb3wM"
slug: "ransomware-linux-explained"
published: "2025-04-04"
duration: "4:04"
recency_rank: 39
raw: "../raw/ransomware-linux-explained.md"
tags: [ransomware, seguridad, aes, rsa, cifrado, lockbit, backup, malware]
created: "2026-08-08"
updated: "2026-08-08"
---

# Ransomware - Linux Explained

En clave de humor: el sistema sufre un ransomware tipo LockBit 2.0 para Linux tras abrir un PDF adjunto. Explicación técnica del ataque: el ransomware solo cifra directorios con datos de usuario (no /boot, /sys, /proc) para que el sistema siga funcionando; genera una clave simétrica AES-256 con la que cifra los ficheros, y después cifra esa clave con una clave pública asimétrica RSA embebida en su código. La llave cifrada que acompaña a la nota de rescate es la clave AES envuelta, inutilizable sin la clave privada RSA que solo tiene el ciberdelincuente. Si además exfiltra los datos antes de cifrar, se habla de doble extorsión (LockBit 2.0 puede configurarse para ambas). Rut revisa el firewall: no hay exfiltración. La defensa: backup de menos de 48 horas del sistema completo, notificación del incidente, restauración de la copia y descarte de la imagen actual por si el malware instaló algo más. Lección: insistir en las copias de seguridad.

## Concepts covered

- [Ransomware](../concepts/ransomware.md)
- [Cifrado híbrido: AES-256 + RSA](../concepts/aes-rsa.md)
- [Doble extorsión](../concepts/doble-extorsion.md)
- [El backup como defensa](../concepts/backup-defensa.md)

## Entities

- [LockBit](../entities/organizations/lockbit.md)

## Key moments

- **[0:00:33]** El ataque: medio directorio personal cifrado tras abrir un PDF
- **[0:01:41]** Nota de rescate firmada por LockBit; solo cifra directorios de datos de usuario
- **[0:02:22]** Clave AES-256 cifra los ficheros; se envuelve con RSA pública embebida en el código
- **[0:03:05]** Sin exfiltración según el firewall; el doble extorsión (exfiltración + cifrado)
- **[0:03:23]** La defensa: backup de hace menos de 48 horas, restaurar y notificar

## Transcript

[Raw transcript](../raw/ransomware-linux-explained.md)
