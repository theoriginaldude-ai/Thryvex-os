<p align="center"><img src="packages/thryvex-base/etc/calamares/branding/thryvex/logo.svg" width="96" alt="Thryvex OS logo"></p>

# Thryvex OS

A lightweight, dark-themed desktop Linux built on **Debian 13 "trixie"**, with security tools you install on demand.
It is an early preview (v0.1): try it in a virtual machine, not on a computer whose data you need.

![Desktop](docs/screenshots/desktop.png)

## Features
- **Light desktop:** labwc (Wayland), a floating panel, app launcher, notifications, lock screen and four workspaces. 401 MiB used at idle in the build 8 test (QEMU, 2 vCPU, about 2 GiB RAM).
- **Built-in VPN:** [Proton VPN](https://protonvpn.com/) is preinstalled; open it with **VPN** in the panel. It needs a free Proton account. *(Added after build 8; connecting is not yet tested.)*
- **File Explorer, Recycle Bin and Claude** pinned to the desktop. The icons cannot be removed.
- **Browser tab:** a small tab at the top right grows on hover and offers Firefox or Tor Browser, both included.
- **Graphical sign-in screen**, falling back to a text one if it cannot start.
- **Claude**, installed on request from Anthropic's official repository. Your own account is needed; working on the computer needs a paid plan.
- **Graphical installer** (Calamares) with a dark Thryvex theme. *(One test installation succeeded; see [TESTING](docs/TESTING.md).)*
- **NexShare:** file sharing through [LocalSend](https://github.com/localsend/localsend), unmodified, with a Bluetooth option.
- **CyberDeck:** install security tools one by one from Debian. Use them only on systems you own or are authorised to test.
- **Secure defaults:** incoming connections blocked by firewall, automatic security updates.
- **Plain Debian underneath:** APT and `.deb` packages work as usual.

## Screenshots
From the build 8 boot test in a virtual machine, unless noted.

| **Desktop** | **Sign-in screen *** |
|---|---|
| ![Desktop](docs/screenshots/desktop.png) | ![Sign-in screen *](docs/screenshots/login.png) |

| **Browser tab, hovered *** | **Recycle Bin with files** |
|---|---|
| ![Browser tab, hovered *](docs/screenshots/browser-tab.png) | ![Recycle Bin with files](docs/screenshots/recycle-bin-full.png) |

| **Firefox** | **Tor Browser** |
|---|---|
| ![Firefox](docs/screenshots/firefox.png) | ![Tor Browser](docs/screenshots/tor-browser.png) |

| **Claude, before installing** | **File Explorer** |
|---|---|
| ![Claude, before installing](docs/screenshots/claude.png) | ![File Explorer](docs/screenshots/files.png) |

| **CyberDeck** | **NexShare (LocalSend)** |
|---|---|
| ![CyberDeck](docs/screenshots/cyberdeck.png) | ![NexShare (LocalSend)](docs/screenshots/nexshare.png) |

| **Terminal** | **Boot menu** |
|---|---|
| ![Terminal](docs/screenshots/terminal.png) | ![Boot menu](docs/screenshots/boot-menu.png) |

| **Installer welcome *** | **Country and time zone **** |
|---|---|
| ![Installer welcome *](docs/screenshots/installer.png) | ![Country and time zone **](docs/screenshots/installer-location-preview.png) |

**Account setup \*\***

![Account setup](docs/screenshots/installer-account-preview.png)

\* Taken while testing the build 6 fixes. \*\* Preview of the installer theme rendered on Ubuntu.

## Get it
Download `thryvex.img` from [Releases](../../releases). A release marked **Pre-release** did not pass the boot test.
Then follow the [installation guide](docs/INSTALL.md).

## Documentation
- [Installation guide](docs/INSTALL.md)
- [What has been tested](docs/TESTING.md)
- [Status and roadmap](docs/STATUS.md)
- [Architecture](docs/ARCHITECTURE.md), [NexShare](docs/NEXSHARE.md), [memory use](docs/RAM-BUDGET.md)

## Build it yourself
`sudo ./scripts/docker-build.sh` on any Linux with Docker writes `out/thryvex.img`.
Pushing code to `main` builds, boot-tests and publishes it with GitHub Actions.

## License
See [LICENSE](LICENSE). Bundled software keeps its own license.
