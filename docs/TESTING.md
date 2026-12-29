# What has been tested

"Passed" means it was observed working. Anything not listed as passed should be treated as untested.

## Automated boot test, build 3
QEMU/KVM, 2 vCPU, 2048 MiB, virtio graphics. The kernel is started directly, so this does not test the bootloader.

| Check | Result |
|---|---|
| Boots to the desktop; panel running | Passed |
| System identifies as Thryvex OS | Passed |
| Firewall rules loaded | Passed |
| Terminal, file manager, CyberDeck, LocalSend open | Passed |
| Installer opens | **Failed** (permission error; fixed after build 3, awaiting retest) |
| Idle memory | 365 MiB |

## Other checks

| Check | Result |
|---|---|
| Boot menu appears, BIOS and UEFI (USB disk in QEMU) | Passed; the menu entry itself was not started |
| Unit tests | Passed |
| Installer theme pages | Previewed on Ubuntu only |
| Desktop icons draw | Seen on Ubuntu only; awaiting boot test |

## Not tested yet
Installation to disk, disk encryption, Secure Boot, real hardware, VirtualBox, VMware, Wi-Fi, Bluetooth,
sending a file between two devices, installing CyberDeck tools, automatic updates.
