"""A small tab at the top of the desktop that grows on hover and offers the two browsers."""
import os
import pathlib
import subprocess

import gi

gi.require_version("Gdk", "3.0")
gi.require_version("Gtk", "3.0")
gi.require_version("GtkLayerShell", "0.1")
from gi.repository import Gdk, GdkPixbuf, GLib, Gtk, GtkLayerShell  # noqa: E402

SMALL, BIG = 18, 48
TOR_ICON = "/usr/share/thryvex/tor/icon.png"
BROWSERS = (
    ("Firefox", "firefox-esr", ["firefox-esr"]),
    ("Tor Browser", TOR_ICON, ["thryvex-tor-browser"]),
)
FALLBACK = pathlib.Path(__file__).resolve().parents[4] / "share/thryvex/icons/web.svg"
CSS = b"""
window { background: transparent; }
.dock { background: rgba(15,18,36,0.45); border: 1px solid rgba(255,255,255,0.18); border-radius: 16px; padding: 3px 6px; }
.dock.open { background: rgba(15,18,36,0.88); border-color: rgba(125,226,255,0.6); padding: 8px 10px; }
.dock button { background: none; border: none; box-shadow: none; border-radius: 12px; padding: 3px 8px; }
.dock button:hover { background: rgba(125,226,255,0.18); }
.dock label { color: #ffffff; }
"""


def icon(name, size):
    """The browser's own icon, or our plain globe if it cannot be loaded."""
    try:
        if os.path.isabs(name):
            return GdkPixbuf.Pixbuf.new_from_file_at_size(name, size, size)
        return Gtk.IconTheme.get_default().load_icon(name, size, Gtk.IconLookupFlags.FORCE_SIZE)
    except GLib.Error:
        return GdkPixbuf.Pixbuf.new_from_file_at_size(str(FALLBACK), size, size)


class Dock:
    def __init__(self):
        self.window = Gtk.Window()
        visual = self.window.get_screen().get_rgba_visual()
        if visual:
            self.window.set_visual(visual)
        # Bottom layer: part of the desktop, so it never covers a window's close button.
        GtkLayerShell.init_for_window(self.window)
        GtkLayerShell.set_layer(self.window, GtkLayerShell.Layer.BOTTOM)
        for edge, margin in ((GtkLayerShell.Edge.TOP, 10), (GtkLayerShell.Edge.RIGHT, 16)):
            GtkLayerShell.set_anchor(self.window, edge, True)
            GtkLayerShell.set_margin(self.window, edge, margin)

        self.box = Gtk.EventBox()
        self.box.get_style_context().add_class("dock")
        self.box.add_events(Gdk.EventMask.ENTER_NOTIFY_MASK | Gdk.EventMask.LEAVE_NOTIFY_MASK)
        self.box.connect("enter-notify-event", self.enter)
        self.box.connect("leave-notify-event", self.leave)
        row = Gtk.Box(spacing=4)
        self.box.add(row)
        self.items = []
        for title, name, command in BROWSERS:
            button = Gtk.Button()
            inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
            image, label = Gtk.Image(), Gtk.Label(label=title, no_show_all=True)
            inner.add(image)
            inner.add(label)
            button.add(inner)
            button.connect("clicked", lambda _b, c=command: subprocess.Popen(c, start_new_session=True))
            row.add(button)
            self.items.append((name, image, label))
        self.window.add(self.box)
        self.pending = None
        self.show(False)
        self.window.show_all()

    def show(self, big):
        context = self.box.get_style_context()
        (context.add_class if big else context.remove_class)("open")
        self.box.set_opacity(1.0 if big else 0.7)
        for name, image, label in self.items:
            image.set_from_pixbuf(icon(name, BIG if big else SMALL))
            label.set_visible(big)
        self.window.resize(1, 1)  # shrink back to fit

    def enter(self, *_args):
        if self.pending:
            GLib.source_remove(self.pending)
            self.pending = None
        self.show(True)

    def leave(self, _widget, event):
        # Moving onto one of the buttons also counts as "leaving" the box: ignore that.
        if event.detail != Gdk.NotifyType.INFERIOR and not self.pending:
            self.pending = GLib.timeout_add(300, self.collapse)

    def collapse(self):
        self.pending = None
        self.show(False)
        return False


def main():
    provider = Gtk.CssProvider()
    provider.load_from_data(CSS)
    Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), provider,
                                             Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    Dock()
    Gtk.main()
