# Status, v0.1

**Tested so far:** unit tests (metrics, privileged helper allow-list, greetd config), our `.deb` builds,
repository signing, firewall syntax, app windows opening under a virtual display on Ubuntu. **The image has not been built or booted yet.**

**Written, not yet verified on a booted system:** desktop, login, firewall, apps, NexShare integration,
installer, boot test.

**Not done:** background blur and animations, custom file manager (Thunar is used), custom terminal code
(kitty is configured), Wi-Fi Direct, hosted package repository,
Secure Boot testing, physical hardware testing, VirtualBox/VMware testing, offline installation
(the Debian bootloader step may need a network).

**Not in Debian, so not in the catalog:** Kismet and OWASP ZAP (need their upstream repositories).

## Roadmap
1. First green CI build; fix what breaks; record RAM.
2. Install test in a VM (BIOS, UEFI, encrypted).
3. Visual polish; decide on Wayfire.
4. NexShare transports. 5. Hosted signed repository. 6. Hardware testing.
