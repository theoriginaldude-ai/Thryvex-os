import subprocess

from gi.repository import GLib

from . import metrics as m
from .ui import Gtk, box, label, scrolled, window


def run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return "Not available"


def main():
    win = window("Thryvex Dashboard", 760, 620)
    root = box()
    grid = Gtk.Grid(column_spacing=10, row_spacing=10, column_homogeneous=True)
    values = {}
    for i, name in enumerate(["CPU", "Memory", "Disk", "Download", "Upload", "Battery", "Temperature", "GPU"]):
        card = box(css="card")
        card.add(label(name, "dim"))
        values[name] = label("…", "big" if name != "GPU" else None)
        values[name].set_line_wrap(True)
        values[name].set_max_width_chars(20)
        card.add(values[name])
        grid.attach(card, i % 4, i // 4, 1, 1)
    root.add(grid)
    gpu = [l.split(": ", 1)[-1] for l in run(["lspci"]).splitlines() if "VGA" in l or "3D controller" in l]
    values["GPU"].set_text("\n".join(gpu) or "Unknown")

    tabs = Gtk.Notebook()
    views = {}
    for name in ("Processes", "Connections"):
        view = Gtk.TextView(editable=False, monospace=True)
        views[name] = view.get_buffer()
        tabs.append_page(scrolled(view), Gtk.Label(label=name))
    root.pack_start(tabs, True, True, 0)
    win.add(root)

    state = {"cpu": m.cpu_times(), "net": m.net_bytes()}

    def tick():
        cpu, net = m.cpu_times(), m.net_bytes()
        used, total = m.memory()
        dused, dtotal = m.disk()
        values["CPU"].set_text(f"{m.cpu_percent(state['cpu'], cpu):.0f}%")
        values["Memory"].set_text(f"{m.human(used)} / {m.human(total)}")
        values["Disk"].set_text(f"{m.human(dused)} / {m.human(dtotal)}")
        values["Download"].set_text(m.human((net[0] - state["net"][0]) / 2) + "/s")
        values["Upload"].set_text(m.human((net[1] - state["net"][1]) / 2) + "/s")
        values["Battery"].set_text(m.battery())
        values["Temperature"].set_text(m.temperature())
        state.update(cpu=cpu, net=net)
        if tabs.get_current_page() == 0:
            views["Processes"].set_text("\n".join(run(["ps", "-eo", "pid,user,pcpu,rss,comm", "--sort=-pcpu"]).splitlines()[:30]))
        else:
            views["Connections"].set_text(run(["ss", "-tunap"]))
        return True

    tick()
    GLib.timeout_add_seconds(2, tick)
    win.show_all()
    Gtk.main()
