"""File Explorer and Recycle Bin pinned to the desktop.

The icons are drawn by this program and are not files, so they cannot be moved or deleted.
"""
import pathlib
import subprocess

import gi

gi.require_version("Gdk", "3.0")
gi.require_version("Gtk", "3.0")
gi.require_version("GtkLayerShell", "0.1")
from gi.repository import Gdk, GdkPixbuf, Gio, GLib, Gtk, GtkLayerShell  # noqa: E402

CSS = b"""
window { background: transparent; }
.icon { border-radius: 14px; padding: 8px; }
.icon:hover { background: rgba(125,226,255,0.16); }
.icon label { color: #ffffff; text-shadow: 0 1px 3px #000000; }
"""
ITEMS = (
    ("files", "File Explorer", "files.svg", ["thunar"]),
    ("trash", "Recycle Bin", "bin-empty.svg", ["thunar", "trash:///"]),
    ("claude", "Claude", "assistant.svg", ["thryvex-claude"]),
)
TRASH = Gio.File.new_for_uri("trash:///")


def bin_icon(count):
    return "bin-full.svg" if count else "bin-empty.svg"


def art(name):
    # usr/lib/python3/dist-packages/thryvex/desktop.py -> usr/share/thryvex/icons
    icons = pathlib.Path(__file__).resolve().parents[4] / "share/thryvex/icons"
    return GdkPixbuf.Pixbuf.new_from_file_at_size(str(icons / name), 64, 64)


def trash_count():
    try:
        return TRASH.query_info("trash::item-count", Gio.FileQueryInfoFlags.NONE, None).get_attribute_uint32(
            "trash::item-count")
    except GLib.Error:
        return 0


def launch(command):
    subprocess.Popen(command, start_new_session=True)


def empty_bin():
    dialog = Gtk.MessageDialog(message_type=Gtk.MessageType.WARNING, buttons=Gtk.ButtonsType.OK_CANCEL,
                               text="Empty the Recycle Bin?")
    dialog.format_secondary_text("Everything in it will be permanently deleted.")
    if dialog.run() == Gtk.ResponseType.OK:
        launch(["gio", "trash", "--empty"])
    dialog.destroy()


def on_press(_widget, event, key, command):
    if event.button == 1 and event.type == Gdk.EventType._2BUTTON_PRESS:
        launch(command)
        return True
    if event.button == 3:
        menu = Gtk.Menu()
        entries = [("Open", lambda _i: launch(command))]
        if key == "trash":
            entries.append(("Empty Recycle Bin", lambda _i: empty_bin()))
        for title, action in entries:
            item = Gtk.MenuItem(label=title)
            item.connect("activate", action)
            menu.append(item)
        menu.show_all()
        menu.popup_at_pointer(event)
        return True
    return False


def on_drop(_widget, context, _x, _y, data, _info, time):
    moved = False
    for uri in data.get_uris():
        try:
            Gio.File.new_for_uri(uri).trash(None)
            moved = True
        except GLib.Error as error:
            launch(["notify-send", "Recycle Bin", error.message])
    Gtk.drag_finish(context, moved, False, time)


def main():
    screen = Gdk.Screen.get_default()
    provider = Gtk.CssProvider()
    provider.load_from_data(CSS)
    Gtk.StyleContext.add_provider_for_screen(screen, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

    window = Gtk.Window()
    visual = screen.get_rgba_visual()
    if visual:
        window.set_visual(visual)
    GtkLayerShell.init_for_window(window)
    GtkLayerShell.set_layer(window, GtkLayerShell.Layer.BOTTOM)
    for edge in (GtkLayerShell.Edge.TOP, GtkLayerShell.Edge.LEFT):
        GtkLayerShell.set_anchor(window, edge, True)
        GtkLayerShell.set_margin(window, edge, 20)

    column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    images = {}
    for key, title, icon, command in ITEMS:
        box = Gtk.EventBox(visible_window=True)
        box.get_style_context().add_class("icon")
        inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        images[key] = Gtk.Image.new_from_pixbuf(art(icon))
        inner.add(images[key])
        inner.add(Gtk.Label(label=title))
        box.add(inner)
        box.connect("button-press-event", on_press, key, command)
        box.connect("enter-notify-event", lambda w, _e: w.set_state_flags(Gtk.StateFlags.PRELIGHT, False))
        box.connect("leave-notify-event", lambda w, _e: w.unset_state_flags(Gtk.StateFlags.PRELIGHT))
        if key == "trash":
            box.drag_dest_set(Gtk.DestDefaults.ALL, [], Gdk.DragAction.COPY | Gdk.DragAction.MOVE)
            box.drag_dest_add_uri_targets()
            box.connect("drag-data-received", on_drop)
        column.add(box)
    window.add(column)

    def refresh(*_args):
        images["trash"].set_from_pixbuf(art(bin_icon(trash_count())))
        return True

    refresh()
    try:
        monitor = TRASH.monitor_directory(Gio.FileMonitorFlags.NONE, None)
        monitor.connect("changed", refresh)
    except GLib.Error:
        pass  # no change events on this system; the timer below still updates the icon
    GLib.timeout_add_seconds(3, refresh)
    window.show_all()
    Gtk.main()
