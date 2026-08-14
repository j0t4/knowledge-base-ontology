---
type: "source"
title: "HackMyVM - Venus - Level 18"
description: "Nivel 18 de HackMyVM Venus: la contraseña de Frida está en un zip protegido; se extrae el hash con zip2john y se crackea con john + rockyou.txt, mostrando además una alternativa ineficiente con unzip en un bucle while y su versión paralelizada con parallel."
youtube_id: "SZa-Vw6H4BE"
url: "https://www.youtube.com/watch?v=SZa-Vw6H4BE"
slug: "hackmyvm-venus-level-18"
published: "2026-01-19"
duration: "3:06"
recency_rank: 29
raw: "../raw/hackmyvm-venus-level-18.md"
tags: [hackmyvm, venus, zip2john, john, rockyou, parallel, ctf]
created: "2026-08-08"
updated: "2026-08-08"
---

# HackMyVM - Venus - Level 18

El nivel plantea un fichero protected.zip con la contraseña de Frida dentro. Rockyou.txt existe en el sistema pero solo contiene cinco contraseñas y ninguna sirve, así que la estrategia cambia: se copia el zip a la máquina local por SCP, se extrae su hash con zip2john a un fichero, y se lanza john contra el wordlist rockyou.txt local, que al instante encuentra la contraseña: 1 2 3. Alternativa didáctica (ineficiente) en la propia máquina: un bucle while que recorre rockyou.txt línea a línea probando cada contraseña con unzip -P; como es secuencial y lento, se paraleliza con parallel -j3 (tres de los cuatro cores) con --halt now,success=1 para parar en cuanto una contraseña acierte, y line-buffer para la salida del comando unzip.

## Concepts covered

- [zip2john + john (John the Ripper)](../concepts/zip2john.md)
- [Fuerza bruta paralelizada con parallel](../concepts/parallel-bash.md)

## Entities

- [HackMyVM](../entities/organizations/hackmyvm.md)
- [John the Ripper](../entities/tools/john-the-ripper.md)
- [RockYou wordlist](../entities/tools/rockyou.md)

## Key moments

- **[0:00:00]** Objetivo: password de Frida en protected.zip; rockyou.txt en la máquina solo tiene 5 contraseñas
- **[0:00:36]** Copiar el zip a la máquina local con SCP
- **[0:00:53]** zip2john extrae el hash del zip; john + rockyou.txt crackea: 1 2 3
- **[0:01:35]** Alternativa: bucle while con unzip -P probando cada línea del diccionario
- **[0:01:50]** Paralelizar con parallel -j3, --halt now,success=1 y line-buffer

## Transcript

[Raw transcript](../raw/hackmyvm-venus-level-18.md)
