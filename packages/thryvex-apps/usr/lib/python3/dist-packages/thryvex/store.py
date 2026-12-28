"""Software center and CyberDeck: install/remove catalog tools through APT."""
import shutil
import subprocess

from gi.repository import GLib

from .catalog import CATALOG, SECURITY
from .ui import Gtk, box, label, scrolled, window

NOTICE = ("Use these tools only on systems and networks you own or have written permission to test.")


def installed(pkg):
    r = subprocess.run(["dpkg-query", "-W", "-f=${Status}", pkg], capture_output=True, text=True)
    return r.stdout.endswith(" installed")


def main(security_only=False):
    title = "CyberDeck" if security_only else "Thryvex Software"
    win = window(title, 780, 640)
    root = box()
    root.add(label(title, "title"))
    if security_only:
        n = label(NOTICE, "dim")
        n.set_line_wrap(True)
        root.add(n)
    status = label("", "dim")
    tabs = Gtk.Notebook()
    rows = []

    def refresh():
        for pkg, cmd, act, launch in rows:
            have = installed(pkg)
            act.set_label("Remove" if have else "Install")
            act.set_sensitive(True)
            launch.set_sensitive(have and cmd is not None)

    def apt(_button, pkg):
        action = "remove" if installed(pkg) else "install"
        if not shutil.which("pkexec"):
            status.set_text("pkexec is missing")
            return
        for row in rows:
            row[2].set_sensitive(False)
        status.set_text(f"Running: {action} {pkg} …")
        proc = subprocess.Popen(["pkexec", "/usr/lib/thryvex/apt-helper", action, pkg])

        def done(_pid, code):
            status.set_text(f"{action} {pkg}: " + ("done" if code == 0 else "failed or cancelled"))
            refresh()
        GLib.child_watch_add(GLib.PRIORITY_DEFAULT, proc.pid, done)

    def start(_button, cmd):
        subprocess.Popen(["kitty", "--hold", "sh", "-c", cmd])

    for category, entries in CATALOG.items():
        if security_only and category not in SECURITY:
            continue
        page = box()
        page.set_border_width(8)
        for pkg, desc, cmd, nonfree in entries:
            card = box(False, css="card")
            text = box(spacing=2)
            text.add(label(pkg, "big"))
            text.add(label(desc + (" (needs Debian non-free enabled)" if nonfree else ""), "dim"))
            card.pack_start(text, True, True, 0)
            launch = Gtk.Button(label="Open")
            act = Gtk.Button(label="Install")
            launch.connect("clicked", start, cmd)
            act.connect("clicked", apt, pkg)
            card.pack_end(act, False, False, 0)
            card.pack_end(launch, False, False, 0)
            rows.append((pkg, cmd, act, launch))
            page.add(card)
        tabs.append_page(scrolled(page), Gtk.Label(label=category))
    root.pack_start(tabs, True, True, 0)
    root.add(status)
    win.add(root)
    refresh()
    win.show_all()
    Gtk.main()
