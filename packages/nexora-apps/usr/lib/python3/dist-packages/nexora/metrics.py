"""Read system metrics from /proc and /sys. No daemon: sampled only while a window is open."""
import glob
import os
import shutil


def _read(path):
    try:
        with open(path) as f:
            return f.read().strip()
    except OSError:
        return ""


def cpu_times(text=None):
    text = _read("/proc/stat") if text is None else text
    v = [int(x) for x in text.split("\n", 1)[0].split()[1:9]]
    return sum(v), v[3] + v[4]  # total, idle + iowait


def cpu_percent(prev, cur):
    total, idle = cur[0] - prev[0], cur[1] - prev[1]
    return 0.0 if total <= 0 else 100.0 * (total - idle) / total


def memory(text=None):
    """Return (used_bytes, total_bytes) using MemAvailable."""
    text = _read("/proc/meminfo") if text is None else text
    kib = {line.split(":")[0]: int(line.split()[1]) for line in text.splitlines() if line}
    total = kib["MemTotal"]
    return (total - kib["MemAvailable"]) * 1024, total * 1024


def net_bytes(text=None):
    """Return (received, sent) over all interfaces except loopback."""
    text = _read("/proc/net/dev") if text is None else text
    rx = tx = 0
    for line in text.splitlines()[2:]:
        name, data = line.split(":", 1)
        if name.strip() != "lo":
            f = data.split()
            rx += int(f[0])
            tx += int(f[8])
    return rx, tx


def disk(path="/"):
    u = shutil.disk_usage(path)
    return u.used, u.total


def battery():
    for d in glob.glob("/sys/class/power_supply/BAT*"):
        cap = _read(os.path.join(d, "capacity"))
        if cap:
            return f"{cap}% ({_read(os.path.join(d, 'status'))})"
    return "No battery"


def temperature():
    temps = []
    for p in glob.glob("/sys/class/thermal/thermal_zone*/temp"):
        v = _read(p)
        if v.lstrip("-").isdigit():
            temps.append(int(v) / 1000)
    return f"{max(temps):.0f} °C" if temps else "No sensor"


def human(n):
    for unit in ("B", "KiB", "MiB", "GiB"):
        if n < 1024:
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TiB"
