# Architecture decisions

| Area | Choice | Why | Rejected |
|---|---|---|---|
| Base | Debian 13 trixie, amd64, main + contrib + non-free-firmware | Current stable, supported into 2030 with LTS | Testing: no stable security support |
| Image | live-build, iso-hybrid renamed `.img` | Debian's own live tooling; one raw file boots BIOS and UEFI | Hand-made disk images: more bootloader code to own |
| Installer | Calamares with calamares-settings-debian | Mature partitioning, LUKS, users, BIOS/UEFI | Writing our own |
| Compositor | labwc | In Debian, wlroots, small, rounded corners and shadows | Wayfire: has blur and animations, costs more GPU and RAM |
| Login | greetd + tuigreet | No heavy display manager | GDM, SDDM |
| Shell parts | waybar, fuzzel, mako, swaylock | Small, themeable, maintained in Debian | Full desktop environments |
| UI toolkit | Python + GTK3 | GTK3 is already loaded by Thunar and LocalSend | Electron (RAM), Qt as a second toolkit |
| Terminal | kitty + zsh | Tabs, splits, GPU rendering without writing a terminal | foot: lighter, no tabs or splits |
| Firewall | nftables, default deny inbound | Debian default backend | ufw: extra layer |

Known trade-off: labwc has no background blur and no window animations. Panels are translucent only.
If the glass look matters more than RAM, evaluate Wayfire as a second session.

## Packages and repository
Layers: `base.list` (system), `thryvex-base`, `thryvex-desktop`, `thryvex-apps` (our `.deb` files), and optional
tools from `thryvex/catalog.py`, installed on demand. All OS files live in our own paths (`/etc/thryvex`) so
Debian upgrades do not collide with them. `scripts/make-repo.sh` builds a GPG-signed APT repository.
No repository is hosted yet, so Thryvex packages do not update on installed systems. Debian updates do.
