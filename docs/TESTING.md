# What has been tested

"Passed" means it was observed working. Anything not listed should be treated as untested.

## Installation to disk (29 December 2026, build 3, emulated BIOS PC, no encryption)

| Check | Result |
|---|---|
| Installer pages, erase-disk install, all 39 steps | Passed, after adding the missing password dictionary by hand |
| Installed system boots from disk; sign-in; desktop | Passed (text sign-in screen) |

## Faults found and fixed
| Fault | Builds affected |
|---|---|
| Install button did nothing | 1 to 3 |
| Installer rejected every password | 1 to 5 |
| Live session locked itself after 10 minutes | 1 to 5 |
| Installer could not start (module in the wrong folder) | 6 |

## Fixes checked by copying them into a running build 6 VM
Installer starts; sign-in screen accepts the right password and refuses a wrong one; desktop icons; browser tab.

## Not tested yet
Installing with a fixed build, disk encryption, automatic login, UEFI installation, Secure Boot, real hardware,
VirtualBox, VMware, Wi-Fi, Bluetooth, file transfer between devices, installing CyberDeck tools,
installing Claude, browsing with Tor, automatic updates.
