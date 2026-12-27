"""Optional tool catalog. Every entry installs from Debian repositories, on demand."""
# (package, description, launch command or None, needs non-free)
CATALOG = {
    "Wireless": [
        ("aircrack-ng", "Wireless security auditing", "aircrack-ng --help", False),
        ("iw", "Wi-Fi scan, channels and signal", "iw dev", False),
        ("wavemon", "Live wireless signal monitor", "wavemon", False),
        ("bluez-tools", "Bluetooth discovery tools", "bt-device --list", False),
    ],
    "Network": [
        ("nmap", "Port scanning and host discovery", "nmap --help", False),
        ("wireshark", "Packet analysis", "wireshark", False),
        ("tcpdump", "Packet capture", "tcpdump --help", False),
        ("bettercap", "Network attack and monitoring framework", "bettercap --help", False),
        ("bind9-dnsutils", "DNS analysis (dig)", "dig -h", False),
        ("iftop", "Traffic monitoring", "iftop", False),
        ("arp-scan", "Local IP discovery", "arp-scan --help", False),
    ],
    "Web": [
        ("nikto", "Web server scanner", "nikto -Help", True),
        ("testssl.sh", "SSL/TLS testing", "testssl --help", False),
        ("sslscan", "TLS cipher scan", "sslscan --help", False),
        ("httpie", "HTTP analysis client", "http --help", False),
    ],
    "System": [
        ("aide", "File integrity monitoring", None, False),
        ("lynis", "Security and permission audit", "lynis show help", False),
        ("debsecan", "Known vulnerabilities in installed packages", "debsecan", False),
        ("lnav", "Log analysis", "lnav", False),
        ("htop", "Process monitoring", "htop", False),
    ],
    "Developer": [
        ("git", "Version control", "git --help", False),
        ("python3-venv", "Python environments", None, False),
        ("podman", "Containers", "podman --help", False),
        ("build-essential", "Compilers and make", None, False),
        ("vim", "Terminal editor", "vim", False),
        ("geany", "Lightweight IDE", "geany", False),
    ],
    "Apps": [
        ("vlc", "Media player", "vlc", False),
        ("libreoffice", "Office suite", "libreoffice", False),
        ("gimp", "Image editor", "gimp", False),
    ],
}
SECURITY = ("Wireless", "Network", "Web", "System")


def allowed():
    return {entry[0] for entries in CATALOG.values() for entry in entries}
