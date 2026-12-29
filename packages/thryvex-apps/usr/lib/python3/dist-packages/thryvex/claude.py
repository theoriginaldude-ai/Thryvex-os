"""Open Claude, offering to install it first from Anthropic's own repository."""
import os
import shutil
import subprocess

import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk  # noqa: E402

INFO = """Claude is made by Anthropic. Thryvex OS downloads it from Anthropic's official repository \
and you sign in with your own account.

On the free plan you can chat. To have Claude work on this computer (install programs, manage files, \
change settings) you need a paid plan and use the Code tab. Claude asks before it acts, and \
administrator changes ask for your password. Screen control is not available on Linux.

An internet connection is needed."""
INSTALL = ("pkexec /usr/lib/thryvex/apt-helper install claude && "
           "{ setsid -f claude-desktop >/dev/null 2>&1; echo; echo 'Claude is installed.'; } "
           "|| echo 'Installation failed. See the messages above.'; echo 'Press Enter to close.'; read -r _")


def live():
    with open("/proc/cmdline") as handle:
        return "boot=live" in handle.read().split()


def main():
    if shutil.which("claude-desktop"):
        os.execvp("claude-desktop", ["claude-desktop"])
    dialog = Gtk.MessageDialog(message_type=Gtk.MessageType.INFO, text="Get Claude")
    text = INFO
    if live():
        text += "\n\nYou are running the live system: install Thryvex OS first, or Claude is lost on restart."
    dialog.format_secondary_text(text)
    dialog.add_button("Cancel", Gtk.ResponseType.CANCEL)
    dialog.add_button("Install Claude", Gtk.ResponseType.OK)
    answer = dialog.run()
    dialog.destroy()
    if answer == Gtk.ResponseType.OK:
        subprocess.Popen(["kitty", "--title", "Installing Claude", "sh", "-c", INSTALL], start_new_session=True)
