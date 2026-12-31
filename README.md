<p align="center"><img src="packages/thryvex-base/etc/calamares/branding/thryvex/logo.svg" width="96" alt="Thryvex OS logo"></p>

# Thryvex OS

A lightweight, dark-themed desktop Linux built on **Debian 13 "trixie"**, with security tools you install on demand.
It is an early preview (v0.1): try it in a virtual machine, not on a computer whose data you need.

![Desktop](docs/screenshots/desktop.png)

## Features
- **Light desktop:** labwc (Wayland), a floating panel, app launcher, notifications, lock screen and four workspaces. 365 MiB used at idle in the build 3 test (QEMU, 2 vCPU, about 2 GiB RAM).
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
Taken in a virtual machine. Login, installer and browser tab: build 6 with the fixes that follow it.

| Sign-in | Installer |
|---|---|
| ![Sign-in](docs/screenshots/login.png) | ![Installer](docs/screenshots/installer.png) |
| **Browser tab (hovered)** | **File manager** |
| ![Browser tab](docs/screenshots/browser-tab.png) | ![Files](docs/screenshots/files.png) |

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
