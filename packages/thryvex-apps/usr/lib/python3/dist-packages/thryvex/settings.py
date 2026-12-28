import pathlib
import subprocess

from .ui import Gtk, box, label, window

ITEMS = [
    ("Network", ["nm-connection-editor"]),
    ("Bluetooth", ["sh", "-c", "pkexec /usr/bin/systemctl start bluetooth && blueman-manager"]),
    ("Sound", ["pavucontrol"]),
    ("Software", ["thryvex-software"]),
    ("Dashboard", ["thryvex-dashboard"]),
    ("Lock screen", ["swaylock", "-f", "-C", "/etc/thryvex/swaylock.conf"]),
    ("Restart", ["systemctl", "reboot"]),
    ("Shut down", ["systemctl", "poweroff"]),
]
FLAG = pathlib.Path.home() / ".config/thryvex/nexshare-autostart"


def main():
    win = window("Thryvex Settings", 420, 460)
    root = box()
    root.add(label("Settings", "title"))
    for name, cmd in ITEMS:
        b = Gtk.Button(label=name)
        b.connect("clicked", lambda _b, c=cmd: subprocess.Popen(c))
        root.add(b)
    row = box(False, css="card")
    row.pack_start(label("Receive with NexShare at login"), True, True, 0)
    switch = Gtk.Switch(active=FLAG.exists())

    def toggle(sw, _param):
        if sw.get_active():
            FLAG.parent.mkdir(parents=True, exist_ok=True)
            FLAG.touch()
            subprocess.Popen(["localsend_app", "--hidden"])
        else:
            FLAG.unlink(missing_ok=True)

    switch.connect("notify::active", toggle)
    row.pack_end(switch, False, False, 0)
    root.add(row)
    win.add(root)
    win.show_all()
    Gtk.main()
