---
type: "source"
title: "This is how the EU wants to use your operating system"
description: "La UE liberó el 15 de abril la Eudi Wallet (versión de verificación de edad en GitHub) para demostrar mayoría de edad con pruebas de conocimiento cero basadas en el TPM, un diseño Zero Trust que confía solo en el hardware del dispositivo."
youtube_id: "cBU-2axRao4"
url: "https://www.youtube.com/watch?v=cBU-2axRao4"
slug: "this-is-how-the-eu-wants-to-use-your-operating-system"
published: "2026-05-03"
duration: "20:09"
recency_rank: 12
raw: "../raw/this-is-how-the-eu-wants-to-use-your-operating-system.md"
tags: [eudi, verificacion-de-edad, tpm, privacidad, d-bus, pam]
created: "2026-08-08"
updated: "2026-08-08"
---

# This is how the EU wants to use your operating system

Análisis técnico del plan de ejecución de la Comisión Europea para la verificación de edad en cualquier dispositivo, publicado el 15 de abril. Explica la Eudi Wallet (contenedor de identidad soberana con divulgación selectiva y ZKP), el flujo de uso (QR + móvil + prueba criptográfica), los cuatro componentes modulares del blueprint (issuer, wallet, verifier, trusted list), el despliegue local con Docker del verifier backend bajo OpenID 4V, y el papel del TPM/Secure Enclave/StrongBox como actor de confianza (clave privada que jamás sale del chip, atestación remota del hardware). Detalla el onboarding en cuatro pasos (identificación, atestación, llaves, entrega) y el flujo de verificación con D-Bus y PAM en Linux. Repasa vulnerabilidades encontradas (D-Bus Reflector, PID spoofing, parche 1.1.2, validación por APIs de atestación en enero 2026). Cierra con el debate: soberanía digital vs big tech, brecha de hardware, riesgo del euro digital programable y la palanca de revocación.

## Concepts covered

- [Divulgación selectiva](../concepts/divulgacion-selectiva.md)
- [Prueba de conocimiento cero (ZKP)](../concepts/prueba-de-conocimiento-cero.md)
- [Trusted Platform Module (TPM)](../concepts/tpm.md)
- [Secure Enclave y StrongBox](../concepts/secure-enclave.md)
- [Atestación remota del hardware](../concepts/atestacion-remota.md)

## Entities

- [EUDI Wallet](../entities/tools/eudi-wallet.md)
- [D-Bus](../entities/tools/d-bus.md)
- [PAM](../entities/tools/pam.md)
- [OpenID 4V](../entities/tools/openid-4v.md)

## Key moments

- **[0:01:05]** La app Eudi Wallet: contenedor de identidad soberana, no un monedero de cripto
- **[0:02:27]** Se libera la versión 'Mini Wallet': código fuente y especificaciones en GitHub
- **[0:03:57]** Demo de la APK: PIN, biometría, atestación de edad y prueba de conocimiento cero
- **[0:06:37]** Blueprint: cuatro componentes modulares (issuer, wallet, verifier, trusted list)
- **[0:08:00]** Verifier backend desplegado en local con Docker y OpenID 4V
- **[0:09:41]** El TPM: microchip dedicado, clave privada que jamás sale del chip, sensores anti-manipulación
- **[0:12:00]** Onboarding en 4 pasos: identificación, atestación remota del hardware, llaves, entrega
- **[0:15:06]** En Linux: el token viaja por D-Bus y PAM decide si la puerta se abre
- **[0:15:55]** Vulnerabilidades: D-Bus Reflector, PID spoofing, parche 1.1.2, atestación de hardware
- **[0:16:34]** Debate: soberanía digital vs big tech, brecha de hardware, euro digital y revocación

## Transcript

[Raw transcript](../raw/this-is-how-the-eu-wants-to-use-your-operating-system.md)
