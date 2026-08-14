# Log

Append-only ingestion history, newest first. See [SCHEMA.md](SCHEMA.md) §7.

## 2026-08-08

**Canonicalization + full page build.** `scripts/canonicalize.js` merged the 129 per-video extractions into the frozen manifest + taxonomy (405 concepts, 124 entities, 129 sources): cross-video slug dedup, quote assignment, curated theme clustering (12 concept themes, 6 tool themes, 9 source clusters; `scripts/taxonomy.json`), and `scripts/manifest.json` as the single page source of truth. `scripts/write_pages.js` rendered all 658 pages (sources with key moments + provenance, concepts/entities with typed `## Related`/`## Tools` links and `## Sources` quotes). `lib.js` link extraction hardened for brackets inside link text (`El doble corchete [[ ]]`, `find -name '[0-9]*'`). Pipeline green: import → 790 nodes / 2,728 edges, lint 0 errors / 0 warnings, export round-trip + 7 indexes regenerated. Root `index.md` Temas section now lists the 12 concept themes.

## 2026-08-08

**Extraction phase complete (129/129).** Batches 6-13 finished: videos 51-129 de `raw/manifest.json` extraídos y validados (129/129 válidos, schema + citas ≤240 chars). Batches 6-8: serie directorios (`directorio-sys/bin/etc/lib/dev/tmp`), bash restante (`bash-39` rbash, `bash-38` arrays, `bash-36` loops, `bash-32` señales, `bash-30` sustitución de comandos, `bash-29` funciones, `bash-24/23` condicionales y doble corchete, `bash-10/09/08/07/06/05/04/03/02/01` operadores, tuberías, expansión aritmética, virgulilla, expansión de llaves, comillas, no tipado, asignación, shebang, hello world), cmdchallenge-42..1 (serie completa, retos de grep/sort/awk/sed/find/head/tail/uniq/xargs/rename/tac/seq), `copia-de-ficheros-entre-mquinas-linux-con-rsync`, `reset-a-password-in-linux`, `prueba-linux-desde-windows-sin-instalaciones-complejas-4-formas` (WSL2/SSH/virtualización/Cygwin), y comandos exprés `01-comando-man` a `13-comando-rm` (man, alias, ln, echo, cd, pwd, ls, head, touch, mv, mkdir/rmdir, cat, rm). Se añadieron `scripts/validate_extractions.py` y `scripts/trim_quotes.py` (auto-trim ≤240) al tooling. Siguiente fase: canonicalizar (manifest + taxonomy) + escribir páginas + import/lint/export.

## 2026-08-08

**Extraction batch 5 (10/129).** Videos 41-50 de `raw/manifest.json` extraídos y validados (50/50 válidos): serie de directorios Linux Explained — `directorio-home-linux-explained`, `directorio-root-linux-explained`, `directorio-srv-linux-explained` (FHS, /var/www→/srv), `directorio-lostfound-linux-explained` (fsck, ext2/3/4), `directorio-usr-linux-explained` (Unix System Resources, /usr/local, man), `directorio-run-linux-explained` (tmpfs, /run/user/UID, /var/run→/run), `directorios-mnt-y-media-linux-explained` (udev automount), `directorio-proc-linux-explained` (procfs, /proc/PID, /proc/sys), `directorio-var-linux-explained` (rsyslogd, journald, logrotate, spool), más `linux-boot-sequence-linux-explained` (BIOS/UEFI, MBR, initramfs, SysV vs systemd). Quedan: batches 6-13, luego canonicalizar + escribir páginas + import/lint/export.

## 2026-08-08

**Extraction batch 4 (10/129).** Videos 31-40 de `raw/manifest.json` extraídos y validados (40/40 válidos): `gitup` (script de subida git con token), `network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command` (ifupdown, NetworkManager/nmcli, systemd-networkd, Netplan, comando ip), `bash-shell-plantilla-para-scripts` (función nsc con heredoc en .bashrc), `es-fcil-crear-un-demonio-de-linux` (disown, /proc/PID/cwd y fd), `el-gran-debate-de-las-distros-de-linux-parte-2` (Manjaro/TinyCore/RedHat/Parrot/Zorin/openSUSE/Slackware), `hacker-rank-linux-shell-20` (entero solitario, arrays+sort), `ordenar-por-fecha-en-nombre-del-fichero` (sort -t/-k, tac, expansión aritmética), `reset-de-la-contrasea-de-root-linux-explained` (init=/bin/bash, Live CD+chroot, sudo passwd), `ransomware-linux-explained` (AES-256+RSA, doble extorsión, backup), `actualizacin-de-grub-legacy-linux-explained` (migración con chainload). Quedan: batches 5-13, luego canonicalizar + escribir páginas + import/lint/export.

## 2026-08-08

**Extraction batch 3 (10/129).** Videos 21-30 de `raw/manifest.json` extraídos y validados (30/30 válidos): `grub2-gua-total` (reinstalación UEFI/BIOS, LVM+LUKS, consola de rescate, temas, contraseña), `init-in-linux-everything-about-the-first-process-in-the-system` (PID 1, userspace), `hackmyvm-venus-level-50` (find + diccionario 15 chars desde notas Obsidian + fuerza bruta SSH), `why-the-linux-kernel-needs-a-backpack` (initramfs/initrd), `the-engine-that-moves-the-world-linux-kernel-explained` (kernel vs GNU/Linux vs distro), `bash-only-for-ethical-hackers-using-the-system-against-itself` (escáner artesanal /dev/tcp, robots.txt recon, cgi-bin), `hackmyvm-venus-level-23` (permiso de solo ejecución + dict.txt), `linux-does-not-need-a-boot-manager-but-why-should-you-use-one` (EFI Stub, GRUB/systemd-boot/rEFInd/Limine), `hackmyvm-venus-level-18` (zip2john+john, parallel), `this-happens-when-you-start-linux-from-the-power-button-to-the-login` (secuencia de arranque completa). Quedan: batches 4-13, luego canonicalizar + escribir páginas + import/lint/export.

## 2026-08-08

**Extraction batch 2 (10/129).** Videos 11-20 de `raw/manifest.json` extraídos a `scripts/extractions/<slug>.json` y validados (schema + citas ≤240 chars, 20/20 válidos): `6-signs-that-linux-is-for-you`, `this-is-how-the-eu-wants-to-use-your-operating-system` (EUDI Wallet/TPM/ZKP), `are-you-going-to-install-ubuntu-2604-ill-tell-you-what-im-going-to-do` (Full Wayland, inference snaps, 6GB RAM), `solo-bash-para-hackers-ticos-lotl2-living-off-the-land` (LOTL2, crawler/fuzzing/diccionario en bash puro), `the-moment-has-arrived-ubuntu-2604-or-fedora-44` (NT Sync, DNF5, BitLocker), `ive-seen-the-systemd-code-its-been-deleted` (birthdate/userdb, revert), `unchanging-distros-are-they-for-you-with-proofs` (OSTree/Flatpak/Distrobox en Bazzite), `gnome-50-is-here` (Mutter Wayland puro, Glycin, systemd-homed), `understand-the-chroot-command-once-and-for-all` (ritual de bindings), `systemd-boot-gua-total` (XBOOTLDR, UKI, LUKS). Quedan: batches 3-13, luego canonicalizar + escribir páginas + import/lint/export.

## 2026-08-08

**Initial fetch.** Full back catalog of @sec2john (129 long-form videos)
fetched with yt-dlp (impersonate=chrome, player_client=android, es.* captions,
resumed from an interrupted run at 35/129 via a new `--skip-existing` flag in
`fetch_transcripts.py`). 129 raw transcripts + `raw/manifest.json`, 0 skipped.
Bundle scaffolded: `SCHEMA.md`, `README.md`, `index.md`, `roadmap.md`, dirs
(`sources/`, `concepts/`, `entities/{tools,people,organizations}/`), and the
Neo4j tooling copied from `../open-kb-neo4j/scripts` (location-derived ROOT;
`neo4j.bat` points at the shared portable Neo4j).

**Extraction phase.** Per-video concept/entity extraction into
`scripts/extractions/<slug>.json` (Phase 1 of the pipeline guide). Batch 1
(10/129) done: termux, inodes/links, PAM+socat, IA local en móvil, sandboxing
unshare+cgroups, sockets, procesos, /proc, Axiom Linux, gaming. Remaining:
batches 2-13, luego canonicalizar + escribir páginas + import/lint/export.
