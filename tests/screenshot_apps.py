#!/usr/bin/env python3
"""Render each Thryvex window and save a PNG. Run under xvfb-run."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "packages/thryvex-apps/usr/lib/python3/dist-packages"))

from gi.repository import GLib  # noqa: E402

from thryvex import dashboard, settings, store  # noqa: E402
from thryvex.ui import Gdk, Gtk  # noqa: E402

name, out = sys.argv[1], sys.argv[2]
apps = {
    "dashboard": dashboard.main,
    "cyberdeck": lambda: store.main(security_only=True),
    "software": store.main,
    "settings": settings.main,
}


def capture():
    win = Gtk.Window.list_toplevels()
    for w in win:
        if isinstance(w, Gtk.Window) and w.get_visible() and w.get_window():
            gw = w.get_window()
            pix = Gdk.pixbuf_get_from_window(gw, 0, 0, gw.get_width(), gw.get_height())
            pix.savev(out, "png", [], [])
            break
    Gtk.main_quit()
    return False


GLib.timeout_add_seconds(5, capture)
apps[name]()
