"""Record the installer's "log in automatically" choice for thryvex greetd-config."""
import os

import libcalamares


def run():
    user = libcalamares.globalstorage.value("autoLoginUser")
    if user:
        root = libcalamares.globalstorage.value("rootMountPoint")
        os.makedirs(os.path.join(root, "etc/thryvex"), exist_ok=True)
        with open(os.path.join(root, "etc/thryvex/autologin"), "w") as out:
            out.write(user + "\n")
    return None
