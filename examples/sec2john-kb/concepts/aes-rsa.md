---
type: "concept"
title: "Cifrado híbrido: AES-256 + RSA"
description: "Los ficheros se cifran con una clave simétrica AES-256, que a su vez se cifra con una clave pública RSA embebida en el malware."
tags: [aes, rsa, cifrado, criptografia]
videos: [ransomware-linux-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# Cifrado híbrido: AES-256 + RSA

Los ficheros se cifran con una clave simétrica AES-256, que a su vez se cifra con una clave pública RSA embebida en el malware.

## Related

- [Ransomware](./ransomware.md)

## Sources

- [Ransomware - Linux Explained](../sources/ransomware-linux-explained.md) - "[0:02:22] El ransomware genera una llave de cifrado simétrico AES-256 con la que cifra los ficheros, y cuando termina cifra esa llave AES con una clave pública asimétrica RSA que lleva embebida en el código." · "[0:02:37] La llave AES cifrada no se puede utilizar sin descifrar primero, y es la que acompaña a la nota de rescate: una llave cifrada con otra llave."
