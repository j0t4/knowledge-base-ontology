# Tools & Products

Tools, products, and frameworks referenced across the videos.

## Herramientas CLI
- [Alpine Linux](alpine-linux.md) - Distribución mínima y ligera, usada en el escenario de reinstalación para levantar un sistema dentro de un búnker LVM+LUKS.
- [Anaconda (instalador de Fedora)](anaconda.md) - Instalador de Fedora que en la 44 se centra en la higiene del sistema, dejando de crear perfiles de red basura por defecto.
- [Apache](apache.md) - Servidor web cuya configuración (apache2.conf) vive en /etc.
- [AppArmor](apparmor.md) - Módulo de seguridad de Linux (LSM) que puede controlar los procesos; su estado por proceso se ve en /proc/PID/attr.
- [AUR (Arch User Repository)](aur.md) - Repositorio comunitario de Arch: si una herramienta existe, está en el AUR, sin repositorios externos de dudosa confianza.
- [Bash](bash.md) - El shell de GNU cuya modalidad restringida rbash limita funciones del usuario.
- [BTRFS](btrfs.md) - Sistema de ficheros con snapshots: permite revertir el sistema a un estado anterior en segundos tras una actualización problemática.
- [Bubblewrap](bubblewrap.md) - Herramienta de sandboxing utilizada por Glycin y por el instalador de Flatpak para aislar procesos.
- [BusyBox](busybox.md) - Caja de herramientas Unix en un solo binario (sh, ls, cp...) para sistemas minimalistas.
- [cat](cat.md) - El comando que concatena ficheros e imprime en la salida estándar.
- [cd](cd.md) - El builtin de la shell que cambia el directorio de trabajo.
- [cryptsetup](cryptsetup.md) - Herramienta para crear y abrir volúmenes cifrados LUKS (cryptsetup luksFormat, cryptsetup open) en el ejercicio final.
- [D-Bus](d-bus.md) - Bus del sistema por el que circulan mensajes entre aplicaciones en Linux; el navegador envía el token de sesión a través de él en el flujo de verificación.
- [DeepSeek](deepseek.md) - Modelo de IA empaquetado por Canonical como inference snap en Ubuntu 26.04 para ejecutarse localmente.
- [Docker](docker.md) - Gestor de contenedores de referencia; aplica seccomp, AppArmor y otras políticas que el sandboxing manual no cubre.
- [echo](echo.md) - El comando que escribe strings en la salida estándar.
- [Emacs](emacs.md) - Editor de texto cuyos ficheros de crash se guardan en /var/lib.
- [EUDI Wallet](eudi-wallet.md) - Contenedor de identidad soberana europeo (European Digital Identity Wallet) que permite demostrar atributos como la mayoría de edad sin entregar datos personales.
- [ext4](ext4.md) - El sistema de ficheros por defecto de muchas distribuciones Linux, familia de los que soporta fsck.
- [Fedora 44](fedora-44.md) - Distribución de Red Hat con GNOME 50 vanilla, DNF5, Btrfs atómico y los compiladores más nuevos; plataforma de innovación para puristas y desarrolladores.
- [Flatpak](flatpak.md) - Mecanismo de instalación de software autocontenido que no rompe nada, con gestión desde la interfaz gráfica.
- [GDB](gdb.md) - Depurador de GNU: internamente usa ptrace para pedir permiso al kernel y controlar el hilo de ejecución de un proceso.
- [Git](git.md) - El sistema de control de versiones distribuido sobre el que se monta el script de subida automatizada.
- [Glycin](glycin.md) - Biblioteca de cargadores de imágenes de GNOME 50 que aísla la decodificación en sandbox Bubblewrap, escrita en Rust.
- [GNOME 50](gnome-50.md) - Nueva versión del escritorio GNOME: Wayland puro, sandboxing de imágenes con Glycin, VRR, escalado fraccional, HDR y color de acento nativo.
- [GNOME OS](gnome-os.md) - Imagen del sistema operativo de referencia de GNOME, diseñado específicamente para probar y desarrollar el escritorio.
- [Gobuster](gobuster.md) - Herramienta de fuzzing web citada como referencia: hace lo que el script casero del vídeo pero de forma probada y óptima.
- [GParted](gparted.md) - Editor de particiones con interfaz gráfica, usado aquí como ISO de rescate arrancable desde el menú de GRUB.
- [Gummiboot](gummiboot.md) - Proyecto independiente original de systemd-boot, absorbido por el equipo de Systemd en 2015.
- [head](head.md) - El comando de las primeras líneas o bytes de un fichero.
- [Hyprland](hyprland.md) - Gestor de ventanas Wayland basado en mosaico, mencionado junto a i3 y Sway como herramienta de productividad con atajos de teclado.
- [ld-linux (ld.so)](ld-linux.md) - El loader dinámico que enlaza las librerías de los ejecutables en tiempo de ejecución.
- [Linux](linux.md) - El kernel que une a todas las distribuciones del debate, aquí personificado.
- [Linux Mint](linux-mint.md) - Distribución derivada de Ubuntu conocida por su facilidad de uso, recomendada en el vídeo como puerta de entrada para usuarios de Windows.
- [ln](ln.md) - El comando que crea enlaces duros y simbólicos entre ficheros.
- [ls](ls.md) - El comando de listado de ficheros y directorios.
- [man](man.md) - La interfaz de los manuales del sistema Unix/Linux.
- [mkdir](mkdir.md) - El comando de creación de directorios.
- [mount --bind](mount-bind.md) - Opción de mount que comparte un directorio entre dos ubicaciones del sistema de ficheros, clave del ritual de chroot.
- [Mutter](mutter.md) - Gestor de ventanas y compositor Wayland de GNOME, convertido en compositor Wayland puro en GNOME 50.
- [mv](mv.md) - El comando que renombra o traslada ficheros y directorios.
- [NetworkManager](networkmanager.md) - El gestor de red de facto en los escritorios Linux, nacido en Red Hat.
- [Nmap](nmap.md) - El escáner de puertos de referencia que en este escenario no está disponible y se sustituye por un escáner en bash puro.
- [ntfy](ntfy.md) - Servicio open source de notificaciones push: envías un POST a una sala y te llega al móvil, sin darte de alta en APIs.
- [Obsidian](obsidian.md) - Aplicación de notas basada en ficheros de texto plano, cuyas notas esconden las cadenas que forman el diccionario de este nivel.
- [Ollama](ollama.md) - Servidor local que gestiona modelos de IA (descarga, ejecución y servidor de fondo) para correr LLMs en tu propio hardware.
- [OpenID 4V](openid-4v.md) - Estándar europeo sobre el que se basan los desafíos criptográficos QR del flujo de verificación de edad de la Eudi Wallet.
- [OpenRGB](openrgb.md) - Alternativa de la comunidad para controlar las luces RGB de periféricos en Linux.
- [PAM](pam.md) - Sistema de módulos de autenticación enchufables de Linux; el script check_fingerprint.sh se engancha vía pam_exec.
- [Podman](podman.md) - Alternativa a Docker para gestionar contenedores, también con seccomp.
- [PuTTY](putty.md) - El cliente SSH más típico para conectarse desde Windows a una consola Linux remota.
- [pwd](pwd.md) - El comando que imprime el directorio de trabajo actual.
- [QEMU/KVM](qemu.md) - Entorno de virtualización usado para probar la ISO de Axiom Linux.
- [rm](rm.md) - El comando de borrado de ficheros y directorios de la línea de comandos.
- [RockYou wordlist](rockyou.md) - Diccionario de contraseñas filtrado de la filtración de RockYou, el wordlist de referencia en pentesting.
- [rpm-ostree](rpm-ostree.md) - Herramienta de línea de comandos para gestionar los deployments e imágenes OSTree en Bazzite y Fedora Atomic.
- [scrcpy](scrcpy.md) - Herramienta que muestra y controla la pantalla de un dispositivo Android desde el PC con ratón y teclado.
- [seccomp](seccomp.md) - Modo seguro de computación del kernel que filtra las syscalls que un proceso puede invocar.
- [SecLists](seclists.md) - Colección de diccionarios de Daniel Miessler para pentesting; en el vídeo se usa raft-small-words (43.000 rutas) para fuzzing web.
- [sed (stream editor)](sed.md) - Editor de flujo que transforma texto carácter a carácter; clave para parsear HTML, limpiar diccionarios y editar ficheros in-place con -i.
- [SELinux](selinux.md) - Módulo de seguridad de Linux para el que se creó originalmente el fichero attrs de cada proceso.
- [sgdisk](sgdisk.md) - Utilidad de particionado GPT usada para cambiar el tipo de partición a Linux root (8304) y habilitar el autodescubrimiento.
- [Snapdragon X Elite](snapdragon-x-elite.md) - Procesador ARM de Qualcomm para portátiles; Ubuntu publica imagen oficial para ser el Windows de reemplazo de la nueva generación ARM.
- [socat](socat.md) - Conector bidireccional de datos entre sockets; aquí se usa con TLS para escuchar y enviar peticiones cifradas entre el móvil y el PC.
- [sudo](sudo.md) - El mecanismo que delega la seguridad del sistema en usuarios privilegiados.
- [touch](touch.md) - El comando que crea ficheros vacíos y modifica sus timestamps.
- [ukify](ukify.md) - Herramienta de Systemd para generar UKI: ukify build --linux --initrd --cmdline --output produce el .efi empaquetado.
- [unshare](unshare.md) - Comando que lanza la syscall homónima del kernel para crear nuevos namespaces y aislar recursos.
- [Vagrant](vagrant.md) - Herramienta de automatización del laboratorio: descarga y levanta las dos máquinas virtuales en VirtualBox con red y usuarios configurados automáticamente.
- [VirtualBox](virtualbox.md) - Uno de los dos hipervisores recomendados para correr máquinas virtuales Linux sobre Windows.
- [Waybar](waybar.md) - Barra de estado para gestores de ventanas Wayland, configurable (espacios de trabajo, CPU/RAM, reloj, módulos personalizados como el pomodoro).
- [Windows Subsystem for Linux (WSL)](wsl.md) - La característica de Windows que ejecuta un Linux real (WSL2) sin dual boot ni virtualización.
- [XDG Desktop Portal](xdg-desktop-portal.md) - Interfaz de portal de escritorio de Linux que iba a añadir un sistema de verificación de edad con fuente para recuperar la edad del usuario.
- [zram](zram.md) - Bloque de RAM reservado que comprime información y la usa como espacio de intercambio: swap ultra rápido en memoria.

## Gaming en Linux
- [AreWeAntiCheatYet](areweanticheatyet.md) - Web de referencia que documenta el estado del anticheat de cada juego en Linux.
- [DXVK](dxvk.md) - El corazón de Proton: traduce las instrucciones Direct3D 10/11 a Vulkan en tiempo real.
- [Heroic Games Launcher](heroic-games-launcher.md) - Cliente nativo open source y ligero para gestionar Epic, GOG y Amazon Games en Linux, con selección de Proton/Wine por título.
- [Lutris](lutris.md) - Manager todo-en-uno que usa scripts comunitarios para instalar juegos de cualquier tienda (EA, Ubisoft, emuladores), con runners intercambiables.
- [Mesa](mesa.md) - Conjunto de drivers gráficos open source integrados en el kernel de Linux; da a las AMD Radeon soporte nativo sin instalar nada.
- [ProtonDB](protondb.md) - Base de datos comunitaria de compatibilidad de juegos con Proton (Platinum/Gold), alimentada por miles de usuarios con hardware real.
- [Steam](steam.md) - La plataforma de Valve que integra Proton y el shader precaching, motor del gaming en Linux.
- [Steam Deck](steam-deck.md) - Consola de Valve con SteamOS inmutable: al bloquear el sistema base, todas las consolas tienen la misma versión del sistema operativo.
- [Steam + Proton](steam-proton.md) - Plataforma de Valve y capa de compatibilidad que permite jugar en Linux a casi todo el catálogo de Windows, a menudo con mejor rendimiento.
- [VKD3D-Proton](vkd3d-proton.md) - Traductor de DirectX 12 a Vulkan, el 'hermano mayor' de DXVK.

## Boot & systemd
- [GRUB](grub.md) - El gestor de arranque GNU, de su versión Legacy 0.97 a la GRUB2 actual.
- [systemd](systemd.md) - El demonio de inicio y manager de servicios cuyo entorno vive en /etc.
- [systemd-boot](systemd-boot.md) - Gestor de arranque UEFI ligero de Systemd (antiguo Gummiboot) con entradas de texto, UKI y autodescubrimiento de particiones.
- [systemd-homed](systemd-homed.md) - Utilidad reciente de Systemd para gestionar usuarios y directorios home; recibiría la interfaz de verificación de edad en el episodio.
- [systemd-nspawn](systemd-nspawn.md) - Contenedor ligero de systemd usado para construir la distro, transportando la configuración DNS del anfitrión.
- [udev](udev.md) - El gestor de dispositivos de Linux que crea los nodos de /dev.

## Diagnóstico y redes
- [curl](curl.md) - Cliente de transferencia de datos por línea de comandos, usado aquí para el recon web y la comprobación de paths.
- [lsof](lsof.md) - Lista los ficheros abiertos por procesos; con -i:puerto hace la búsqueda inversa de qué proceso usa un puerto.
- [netcat](netcat.md) - Navaja suiza de la red: escucha y envía datos por TCP/UDP e incluso crea sockets de dominio Unix (-lU).
- [OpenSSL](openssl.md) - Biblioteca y herramienta criptográfica usada para generar los certificados y cifrar los mensajes del proyecto.
- [rsync](rsync.md) - La utilidad de sincronización de ficheros por transmisión delta.
- [ss (socket statistics)](ss.md) - Comando para listar sockets de red y de dominio Unix con su proceso; reemplazo moderno de netstat.
- [strace](strace.md) - Trazador de syscalls: ejecuta un comando y muestra cada llamada al sistema con sus argumentos y retornos.

## Distros
- [Archiso](archiso.md) - Herramienta oficial para construir ISOs de Arch: perfiles preconfigurados que se clonan y mutan para crear una distro propia.
- [Ubuntu 26.04 LTS (Resolute Raccoon)](ubuntu-26-04.md) - Distribución LTS de Canonical con GNOME 50 Full Wayland, IA local, kernel 7.0, requisito de 6 GB de RAM y modelo híbrido Snap/.deb.

## Plataformas CTF
- [John the Ripper](john-the-ripper.md) - Cracker de contraseñas por wordlist o fuerza bruta, usado aquí contra el hash de un zip.

## Termux & Android
- [ADB (Android Debug Bridge)](adb.md) - Herramienta para depurar y controlar dispositivos Android desde el PC; acceso previo al móvil en el proyecto.
- [Termux](termux.md) - Terminal Linux para Android, base del lado móvil del proyecto (termux-fingerprint, wakelock, termux-boot).
- [Termux:API](termux-api.md) - Add-on de Termux que expone el hardware de Android (batería, cámara, sensores, notificaciones) a scripts Linux mediante comandos como termux-battery-status.
- [Termux:Job Scheduler](termux-job-scheduler.md) - Plugin de Termux equivalente a cron: ejecuta scripts periódicamente (ej. cada 24h) con persistencia entre reinicios.
- [Termux:X11](termux-x11.md) - Servidor gráfico X11 para Termux que permite ejecutar escritorios completos (XFCE, MATE) en el móvil.
