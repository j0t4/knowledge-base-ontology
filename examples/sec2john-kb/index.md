---
okf_version: "0.1"
---

# sec2john KB - Linux, Bash y Hacking Ético

> **Cobertura: 129 videos long-form** del canal [@sec2john](https://www.youtube.com/@sec2john), compilados en conceptos y entidades con 129 resúmenes de fuente sobre ~1.5M palabras de transcripción. Bundle [Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog) (OKF v0.1): grafo sintetizado y densamente enlazado de lo que sec2john enseña (Linux, bash, CTFs, living off the land, internals), **almacenado en Neo4j**.

**Si eres un agente:** lee primero [SCHEMA.md](SCHEMA.md) (el contrato), luego usa este índice para navegar (o `node scripts/query.js "término"` para buscar en el grafo). Sigue los enlaces relativos, no cargues el bundle entero. Toda página termina con `## Sources` citando el vídeo y timestamps; siempre puedes trazar una afirmación hasta la transcripción. Si no puedes responder desde una página, dilo en vez de adivinar.

**Si eres humano:** empieza por el [README](README.md) y navega por temas abajo.

---

## Navigate

- **[Conceptos](concepts/index.md)** - ideas, técnicas, patrones y modelos mentales.
- **[Entidades](entities/index.md)** - herramientas, personas y organizaciones.
  - [Herramientas](entities/tools/index.md) - [Personas](entities/people/index.md) - [Organizaciones](entities/organizations/index.md)
- **[Fuentes](sources/index.md)** - un resumen por vídeo, con procedencia a la transcripción cruda.
- **[Transcripciones crudas](raw/index.md)** - la fuente de verdad inmutable y con timestamps.

## Temas

Elige el tema de tu pregunta y abre los conceptos de cabecera; cada uno enlaza a todo lo relacionado. Para la lista completa usa el [índice de conceptos](concepts/index.md).

- **Procesamiento de texto** - [Atestación remota del hardware](concepts/atestacion-remota.md) - [Comparar hashes con awk](concepts/awk-comparar-hash.md) - [Imprimir la línea anterior con awk](concepts/awk-linea-anterior.md) - [awk NR==25](concepts/awk-nr.md)
- **Comandos esenciales** - [El comando cat](concepts/cat.md) - [cat para imprimir contenidos](concepts/cat-contenidos.md) - [Opciones de cat](concepts/cat-opciones.md) - [El comando cd](concepts/cd.md)
- **Bash scripting** - [El comando alias](concepts/alias.md) - [Concatenar comandos con &&](concepts/and-concatenar.md) - [Anidar expansiones](concepts/anidar-expansiones.md) - [Arrays en bash](concepts/array-bash.md)
- **Linux y sistemas** - [Actualizaciones atómicas](concepts/actualizaciones-atomicas.md) - [Cifrado híbrido: AES-256 + RSA](concepts/aes-rsa.md) - [Age signal y rangos de edad](concepts/age-signal.md) - [Agrupación de comandos con llaves](concepts/agrupacion-comandos.md)
- **Sistema de archivos** - [chmod +x](concepts/chmod-x.md) - [chroot](concepts/chroot.md) - [/bin y /sbin](concepts/directorio-bin.md) - [/etc: configuración del sistema](concepts/directorio-etc.md)
- **Arranque y kernel** - [Anti-cheat a nivel de kernel](concepts/anti-cheat.md) - [Gestor de arranque (bootloader)](concepts/boot-manager.md) - [bootctl](concepts/bootctl.md) - [Casos de uso de chroot](concepts/casos-de-uso-chroot.md)
- **Gaming en Linux** - [Auditoría de gaming antes del salto](concepts/gaming-audit.md) - [Efecto Steam Deck](concepts/steam-deck-effect.md) - [VRR y escalado fraccional](concepts/vrr-escalado.md) - [Wayland para gaming](concepts/wayland-gaming.md)
- **Procesos y servicios** - [Adopción de huérfanos por init](concepts/adopcion-init.md) - [Árbol de procesos y adopción de huérfanos](concepts/arbol-de-procesos.md) - [Autodescubrimiento de particiones (systemd-gpt-auto-generator)](concepts/autodescubrimiento-gpt.md) - [Campo birthdate en userdb](concepts/birthdate.md)
- **Distros y escritorio** - [Btrfs atómico y bootloader unificado](concepts/btrfs-atomico.md) - [Distro de trabajo profundo (deep work)](concepts/deep-work-distro.md) - [Distrobox](concepts/distrobox.md) - [DNF5](concepts/dnf5.md)
- **CTF y seguridad** - [chroot y jaulas para usuarios](concepts/chroot-jaula.md) - [Doble extorsión](concepts/doble-extorsion.md) - [passwd, shadow y sudoers](concepts/etc-seguridad.md) - [Fuerza bruta al login con while read](concepts/fuerza-bruta-login.md)
- **Redes y copias** - [Consola Linux online por SSH](concepts/consola-ssh-remota.md) - [D-Bus](concepts/dbus.md) - [DHCP: IP dinámica](concepts/dhcp.md) - [Escáner de puertos con /dev/tcp](concepts/escaneo-devtcp.md)
- **Termux y móvil** - [Librería C de Android (Bionic)](concepts/bionic-libc.md) - [Linux en Android sin root](concepts/linux-on-android.md) - [Móvil antiguo como servidor casero](concepts/old-phone-as-home-server.md) - [Particiones A/B](concepts/particiones-ab.md)
