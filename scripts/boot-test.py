#!/usr/bin/env python3
"""Boot out/nexora.img in QEMU, capture screenshots and the in-guest RAM report."""
import os
import socket
import subprocess
import sys
import tempfile
import time

IMG = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2])
RAM = os.environ.get("RAM_MB", "2048")
os.makedirs(OUT, exist_ok=True)
work = tempfile.mkdtemp()


def qemu(name, extra):
    mon = f"{work}/{name}.sock"
    cmd = ["qemu-system-x86_64", "-m", RAM, "-smp", "2", "-display", "none", "-vga", "virtio",
           "-monitor", f"unix:{mon},server,nowait", "-serial", f"file:{OUT}/{name}-serial.log",
           "-nic", "user,model=virtio-net-pci"] + extra
    if os.path.exists("/dev/kvm"):
        cmd += ["-enable-kvm", "-cpu", "host"]
    return subprocess.Popen(cmd), mon


def screenshot(mon, path):
    s = socket.socket(socket.AF_UNIX)
    s.connect(mon)
    s.sendall(f"screendump {path}\n".encode())
    time.sleep(3)
    s.close()


def extract(pattern):
    listing = subprocess.check_output(["xorriso", "-indev", IMG, "-find", "/live", "-name", pattern], text=True,
                                      stderr=subprocess.DEVNULL)
    path = sorted(listing.split())[0].strip("'")
    dest = f"{work}/{os.path.basename(path)}"
    subprocess.check_call(["xorriso", "-osirrox", "on", "-indev", IMG, "-extract", path, dest],
                          stderr=subprocess.DEVNULL)
    return dest


def bench():
    """Direct kernel boot so we can add nexora.bench to the command line."""
    p, mon = qemu("bench", ["-kernel", extract("vmlinuz*"), "-initrd", extract("initrd*"),
                            "-append", "boot=live components username=nexora hostname=nexora nexora.bench console=tty0",
                            "-drive", f"file={IMG},format=raw,media=cdrom,readonly=on"])
    log = f"{OUT}/bench-serial.log"
    ok = False
    deadline = time.time() + 900
    while time.time() < deadline and p.poll() is None:
        if os.path.exists(log) and "NEXORA-BENCH-END" in open(log, errors="replace").read():
            ok = True
            break
        time.sleep(5)
    if p.poll() is None:
        screenshot(mon, f"{OUT}/desktop.ppm")
    p.kill()
    return ok


def firmware_boot(name, extra):
    """Boot the image as a USB disk through its own bootloader."""
    p, mon = qemu(name, extra + ["-device", "qemu-xhci",
                                 "-drive", f"if=none,id=usb,file={IMG},format=raw,snapshot=on",
                                 "-device", "usb-storage,drive=usb,bootindex=0"])
    time.sleep(150)
    alive = p.poll() is None
    if alive:
        screenshot(mon, f"{OUT}/{name}.ppm")
    p.kill()
    return alive


ok = bench()
firmware_boot("bios", [])
ovmf = next((f for f in ("/usr/share/ovmf/OVMF.fd", "/usr/share/qemu/OVMF.fd") if os.path.exists(f)), None)
if ovmf:
    firmware_boot("uefi", ["-bios", ovmf])
report = open(f"{OUT}/bench-serial.log", errors="replace").read() if os.path.exists(f"{OUT}/bench-serial.log") else ""
print(report[-6000:])
if not ok or "FAIL " in report:
    sys.exit("boot test failed")
