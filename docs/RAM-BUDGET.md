# Idle RAM

## Measured
| Build | Used (MiB) | Note |
|---|---|---|
| 1 | 401 | |
| 3 | 365 | before the desktop icons were added |
| 8 | 401 | with desktop icons and browser tab |

## Original estimate by part (not measurements)

| Part | Estimate (MiB) |
|---|---|
| Kernel, systemd, journald, udev | 110-150 |
| NetworkManager, wpa_supplicant, polkit | 30-45 |
| labwc + Xwayland (on demand) | 50-80 |
| waybar, swaybg, mako, swayidle, lxpolkit | 70-110 |
| PipeWire, WirePlumber | 20-35 |
| **Total** | **280-420** |
| LocalSend when receiving is enabled | +100-200 |

Target 250-350, ceiling 500. Software rendering in VMs may add memory. The live session also keeps
filesystem changes in RAM, so an installed system can read lower.

Method: QEMU/KVM, 2 vCPU, 2048 MiB, virtio-vga (no 3D), live boot, sampled 120 s after greetd starts;
used = MemTotal - MemAvailable. The report lists running services and top processes.
