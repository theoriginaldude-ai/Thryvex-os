import importlib.machinery
import importlib.util
import pathlib
from xml.etree import ElementTree
import subprocess
import sys
import tempfile
import unittest
import xml.dom.minidom

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packages/thryvex-apps/usr/lib/python3/dist-packages"))
from thryvex import catalog, metrics  # noqa: E402


def load(path):
    loader = importlib.machinery.SourceFileLoader("helper", str(path))
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader("helper", loader))
    loader.exec_module(mod)
    return mod


class Metrics(unittest.TestCase):
    def test_cpu(self):
        a = metrics.cpu_times("cpu 100 0 100 800 0 0 0 0\n")
        b = metrics.cpu_times("cpu 150 0 150 900 0 0 0 0\n")
        self.assertEqual(metrics.cpu_percent(a, b), 50.0)

    def test_memory(self):
        used, total = metrics.memory("MemTotal: 1000 kB\nMemAvailable: 600 kB\n")
        self.assertEqual((used, total), (400 * 1024, 1000 * 1024))

    def test_net_skips_loopback(self):
        row = lambda n, rx, tx: f"{n}: {rx} 0 0 0 0 0 0 0 {tx} 0 0 0 0 0 0 0"
        text = "\n".join(["h1", "h2", row("lo", 9, 9), row("eth0", 5, 7)])
        self.assertEqual(metrics.net_bytes(text), (5, 7))


class Helper(unittest.TestCase):
    def setUp(self):
        self.h = load(ROOT / "packages/thryvex-apps/usr/lib/thryvex/apt-helper")

    def test_allows_catalog_only(self):
        self.assertEqual(self.h.command(["install", "nmap"])[-2:], ["install", "nmap"])
        for bad in (["install", "openssh-server"], ["purge", "nmap"], ["install", "nmap", "x"],
                    ["install", "-oAPT::Update::Pre-Invoke::=id"], []):
            self.assertIsNone(self.h.command(bad))

    def test_catalog_names_are_unique_within_category(self):
        for entries in catalog.CATALOG.values():
            names = [e[0] for e in entries]
            self.assertEqual(len(names), len(set(names)))


class NexShare(unittest.TestCase):
    LAN = "2: wlan0    inet 192.168.1.5/24 scope global wlan0\n"
    VIRTUAL = "3: docker0    inet 172.17.0.1/16 scope global docker0\n"

    def setUp(self):
        self.s = load(ROOT / "packages/thryvex-apps/usr/bin/nexshare-send")

    def test_lan_first(self):
        self.assertEqual(self.s.choose(self.LAN, ["a"]), ["localsend_app", "a"])

    def test_bluetooth_without_lan(self):
        self.assertEqual(self.s.choose(self.VIRTUAL, [__file__]), ["blueman-sendto", __file__])

    def test_folder_without_lan(self):
        self.assertIsNone(self.s.choose("", [str(ROOT)]))


class Icons(unittest.TestCase):
    def test_recycle_bin_art_exists_and_parses(self):
        for name in ("bin-empty.svg", "bin-full.svg", "files.svg"):
            path = ROOT / "packages/thryvex-apps/usr/share/thryvex/icons" / name
            self.assertTrue(ElementTree.parse(path).getroot().tag.endswith("svg"))


class Claude(unittest.TestCase):
    def setUp(self):
        self.h = load(ROOT / "packages/thryvex-apps/usr/lib/thryvex/apt-helper")

    def listing(self, *fingerprints):
        return "".join(f"pub:-:4096:1:X:1:::::::\nfpr:::::::::{f}:\n" for f in fingerprints)

    def test_only_anthropics_single_key_is_accepted(self):
        good = self.h.CLAUDE_FINGERPRINT
        self.assertTrue(self.h.key_matches(self.listing(good)))
        self.assertFalse(self.h.key_matches(self.listing("0" * 40)))
        self.assertFalse(self.h.key_matches(self.listing(good, "0" * 40)))
        self.assertFalse(self.h.key_matches(""))

    def test_helper_installs_only_the_desktop_app(self):
        self.assertEqual(self.h.command(["install", "claude"])[-1], "claude-desktop")
        self.assertIsNone(self.h.command(["remove", "claude"]))


class Installer(unittest.TestCase):
    def test_autologin_only_when_chosen(self):
        import subprocess
        import tempfile
        script = ROOT / "packages/thryvex-base/usr/lib/thryvex/greetd-config"
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            (tmp / "cmdline").write_text("root=/dev/vda1 quiet\n")
            for content, expected in ((None, None), ("test\n", 'user = "test"'), ('a"b\n', None)):
                choice = tmp / "autologin"
                if content is not None:
                    choice.write_text(content)
                subprocess.run(["sh", str(script), str(tmp / "out"), str(tmp / "cmdline"), str(choice)], check=True)
                out = (tmp / "out").read_text()
                if expected:
                    self.assertIn(expected, out)
                else:
                    self.assertNotIn("initial_session", out)

    def test_packages_the_installer_needs_are_listed(self):
        listed = (ROOT / "config/package-lists/installer.list.chroot").read_text().split()
        for name in ("cracklib-runtime", "locales", "keyboard-configuration", "console-setup"):
            self.assertIn(name, listed)

    def test_live_installer_rule_is_narrow_and_live_only(self):
        base = ROOT / "packages/thryvex-base/usr"
        rule = (base / "share/thryvex/live-installer.rules").read_text()
        self.assertIn('action.id == "com.github.calamares.calamares.pkexec.run"', rule)
        self.assertIn('subject.user == "thryvex"', rule)
        unit = (base / "lib/systemd/system/thryvex-live-installer.service").read_text()
        self.assertIn("ConditionKernelCommandLine=boot=live", unit)

    BRAND = ROOT / "packages/thryvex-base/etc/calamares/branding/thryvex"

    def test_branding_files_exist_and_parse(self):
        desc = (self.BRAND / "branding.desc").read_text()
        for name in ("logo.svg", "welcome.svg", "show.qml"):
            self.assertIn(name, desc)
            self.assertTrue((self.BRAND / name).is_file())
        for svg in self.BRAND.glob("*.svg"):
            xml.dom.minidom.parse(str(svg))


class Config(unittest.TestCase):
    def greetd(self, cmdline):
        with tempfile.TemporaryDirectory() as d:
            c = pathlib.Path(d, "cmdline")
            c.write_text(cmdline)
            out = pathlib.Path(d, "g.toml")
            subprocess.check_call(["sh", str(ROOT / "packages/thryvex-base/usr/lib/thryvex/greetd-config"), str(out), str(c)])
            return out.read_text()

    def test_autologin_only_when_live(self):
        self.assertIn("initial_session", self.greetd("quiet boot=live components"))
        self.assertNotIn("initial_session", self.greetd("root=/dev/sda2 quiet"))

    def test_xml_is_well_formed(self):
        for f in ROOT.glob("packages/*/**/*"):
            if f.suffix in (".xml", ".policy"):
                xml.dom.minidom.parse(str(f))


if __name__ == "__main__":
    unittest.main()
