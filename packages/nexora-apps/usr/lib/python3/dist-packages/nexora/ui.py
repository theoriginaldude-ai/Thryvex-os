"""Shared GTK3 styling."""
import gi

gi.require_version("Gdk", "3.0")
gi.require_version("Gtk", "3.0")
from gi.repository import Gdk, Gtk  # noqa: E402

CSS = b"""
window { background: #0d1020; color: #e6e9ff; }
.card { background: rgba(255,255,255,0.05); border: 1px solid rgba(140,160,255,0.18); border-radius: 16px; padding: 14px; }
.title { font-size: 20px; font-weight: bold; }
.big { font-size: 22px; color: #7de2ff; }
.dim { color: #8d93b8; }
notebook, notebook > header, notebook > stack, scrolledwindow, viewport { background: #0d1020; border-color: #232842; }
notebook tab { color: #8d93b8; }
notebook tab:checked { color: #e6e9ff; box-shadow: inset 0 -3px #4f7cff; }
textview, textview text { background: #0a0d1a; color: #cfd5ff; }
button { border-radius: 10px; background: #222845; color: #e6e9ff; border: 1px solid #3b4470; box-shadow: none; text-shadow: none; }
button:hover { background: #2f3760; }
button:disabled { background: #151929; color: #565d82; }
button label { color: inherit; }
switch { background: #222845; border-color: #3b4470; }
switch:checked { background: #4f7cff; }
progressbar progress { background: #4f7cff; }
"""


def window(title, width, height):
    Gtk.Settings.get_default().set_property("gtk-application-prefer-dark-theme", True)
    provider = Gtk.CssProvider()
    provider.load_from_data(CSS)
    Gtk.StyleContext.add_provider_for_screen(
        Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    win = Gtk.Window(title=title)
    win.set_default_size(width, height)
    win.set_border_width(16)
    win.connect("destroy", Gtk.main_quit)
    return win


def label(text, css=None):
    w = Gtk.Label(label=text, xalign=0)
    if css:
        w.get_style_context().add_class(css)
    return w


def box(vertical=True, spacing=10, css=None):
    w = Gtk.Box(orientation=Gtk.Orientation.VERTICAL if vertical else Gtk.Orientation.HORIZONTAL, spacing=spacing)
    if css:
        w.get_style_context().add_class(css)
    return w


def scrolled(child):
    s = Gtk.ScrolledWindow()
    s.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
    s.add(child)
    return s
