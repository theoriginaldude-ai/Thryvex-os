"""Graphical login screen for greetd."""
import os
import pwd
import subprocess
import sys
import threading
import time

import gi

gi.require_version("Gdk", "3.0")
gi.require_version("Gtk", "3.0")
from gi.repository import Gdk, GLib, Gtk  # noqa: E402

from thryvex.greetd import Client, LoginError  # noqa: E402

SESSION = ["/usr/lib/thryvex/session"]
WALLPAPER = "/usr/share/thryvex/wallpaper.png"
CSS = """
window { background-color: #0d1020; background-image: url("%s"); background-size: cover; background-position: center; }
label { color: #e6e9ff; }
.clock { font-size: 72px; font-weight: 300; color: #ffffff; }
.date { font-size: 18px; color: #c3c8ee; }
.card { background: rgba(15,18,36,0.66); border: 1px solid rgba(255,255,255,0.14); border-radius: 24px; padding: 30px 36px; }
.avatar { background-image: linear-gradient(135deg, #7de2ff, #4f7cff 55%%, #8b5cf6); border-radius: 48px; }
.avatar label { color: #0d1020; font-size: 40px; font-weight: bold; }
.name { font-size: 20px; font-weight: bold; }
entry { background: rgba(255,255,255,0.08); color: #ffffff; border: 1px solid rgba(255,255,255,0.18); border-radius: 12px; padding: 10px 12px; box-shadow: none; }
entry:focus { border-color: #7de2ff; }
button { background-image: none; background-color: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.14); border-radius: 12px; padding: 8px 18px; box-shadow: none; text-shadow: none; }
button label { color: #ffffff; }
button:hover { background-color: rgba(125,226,255,0.2); }
button.primary { background-image: linear-gradient(90deg, #4f7cff, #8b5cf6); border: none; padding: 11px; font-weight: bold; }
combobox button { padding: 6px 12px; }
.error { color: #ff9db0; }
""" % WALLPAPER


def people():
    """Real user accounts as (login, display name)."""
    found = []
    for entry in pwd.getpwall():
        if 1000 <= entry.pw_uid < 60000 and not entry.pw_shell.endswith(("nologin", "false")):
            found.append((entry.pw_name, entry.pw_gecos.split(",")[0] or entry.pw_name))
    return found


class Greeter:
    def __init__(self, marker):
        self.marker = marker
        self.users = people()
        self.window = Gtk.Window()
        self.window.connect("destroy", Gtk.main_quit)
        overlay = Gtk.Overlay()
        self.window.add(overlay)

        column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6,
                         halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
        overlay.add(column)
        self.clock = self.label("", "clock")
        self.date = self.label("", "date")
        column.add(self.clock)
        column.add(self.date)

        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12, margin_top=28)
        card.get_style_context().add_class("card")
        column.add(card)
        avatar = Gtk.EventBox(halign=Gtk.Align.CENTER)
        avatar.set_size_request(96, 96)
        avatar.get_style_context().add_class("avatar")
        self.initial = Gtk.Label()
        avatar.add(self.initial)
        card.add(avatar)

        self.name_label = self.label("", "name")
        card.add(self.name_label)
        self.choice = Gtk.ComboBoxText(halign=Gtk.Align.CENTER)
        self.typed = Gtk.Entry(placeholder_text="User name", width_chars=26)
        if len(self.users) > 1:
            for login, shown in self.users:
                self.choice.append(login, shown)
            self.choice.set_active(0)
            self.choice.connect("changed", lambda _c: self.show_user())
            card.add(self.choice)
        elif not self.users:
            card.add(self.typed)

        self.password = Gtk.Entry(visibility=False, placeholder_text="Password", width_chars=26)
        self.password.set_icon_from_icon_name(Gtk.EntryIconPosition.SECONDARY, "view-reveal-symbolic")
        self.password.connect("icon-press", lambda e, *_a: e.set_visibility(not e.get_visibility()))
        self.password.connect("activate", lambda _e: self.sign_in())
        card.add(self.password)
        self.button = Gtk.Button(label="Sign in")
        self.button.get_style_context().add_class("primary")
        self.button.connect("clicked", lambda _b: self.sign_in())
        card.add(self.button)
        self.message = self.label("", "error")
        self.message.set_line_wrap(True)
        self.message.set_max_width_chars(28)
        card.add(self.message)

        power = Gtk.Box(spacing=10, halign=Gtk.Align.END, valign=Gtk.Align.END, margin=24)
        for title, verb in (("Restart", "reboot"), ("Shut down", "poweroff")):
            button = Gtk.Button(label=title)
            button.connect("clicked", lambda _b, v=verb: subprocess.Popen(["systemctl", v]))
            power.add(button)
        overlay.add_overlay(power)

        self.show_user()
        self.tick()
        GLib.timeout_add_seconds(5, self.tick)

    @staticmethod
    def label(text, style):
        label = Gtk.Label(label=text)
        label.get_style_context().add_class(style)
        return label

    def username(self):
        if len(self.users) > 1:
            return self.choice.get_active_id()
        return self.users[0][0] if self.users else self.typed.get_text().strip()

    def show_user(self):
        shown = dict(self.users).get(self.username(), "Sign in")
        self.name_label.set_text(shown)
        self.name_label.set_visible(len(self.users) == 1)
        self.initial.set_text(shown[:1].upper())

    def tick(self):
        self.clock.set_text(time.strftime("%H:%M"))
        self.date.set_text(time.strftime("%A, %d %B"))
        return True

    def busy(self, state):
        self.button.set_sensitive(not state)
        self.password.set_sensitive(not state)
        self.button.set_label("Signing in..." if state else "Sign in")

    def sign_in(self):
        user, secret = self.username(), self.password.get_text()
        if not user or not self.button.get_sensitive():
            return
        self.message.set_text("")
        self.busy(True)
        threading.Thread(target=self.authenticate, args=(user, secret), daemon=True).start()

    def authenticate(self, user, secret):
        try:
            Client(os.environ["GREETD_SOCK"]).login(user, secret, SESSION)
        except (LoginError, OSError, KeyError, ValueError) as error:
            GLib.idle_add(self.failed, str(error))
        else:
            GLib.idle_add(Gtk.main_quit)

    def failed(self, text):
        self.busy(False)
        self.message.set_text(text)
        self.password.set_text("")
        self.password.grab_focus()


def main():
    Gtk.Settings.get_default().set_property("gtk-application-prefer-dark-theme", True)
    provider = Gtk.CssProvider()
    provider.load_from_data(CSS.encode())
    Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), provider,
                                             Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    greeter = Greeter(sys.argv[1] if len(sys.argv) > 1 else None)
    greeter.window.fullscreen()
    greeter.window.show_all()
    greeter.show_user()
    greeter.password.grab_focus()
    if greeter.marker:  # tells the wrapper the screen really appeared, so no text fallback is needed
        with open(greeter.marker, "w") as out:
            out.write("shown\n")
    Gtk.main()
