# NexShare

NexShare is the official LocalSend 1.19.0 `.deb` (Apache-2.0), pinned by SHA-256, plus desktop integration.
LocalSend is not modified. It handles discovery (multicast, port 53317), HTTPS transfer, accept prompts,
folders, drag and drop and progress.

| Integration | State |
|---|---|
| Thunar "Send with NexShare" | configured |
| Panel button and tray | configured |
| Receive at login | opt-in in Settings (keeps idle RAM low) |
| Firewall | 53317 open to private and link-local addresses only |
| Bluetooth | manual "Send over Bluetooth" (Blueman OBEX, pair first) |
| Wi-Fi Direct | not implemented |
| Automatic transport choice | local network, then Bluetooth (`nexshare-send`); Wi-Fi Direct step missing |

## Transport order (agreed)
1. Existing local network (LocalSend).
2. Wi-Fi Direct (not built yet; wpa_supplicant P2P would give LocalSend an IP link).
3. Bluetooth OBEX (files only, pair first).

The choice only checks that this computer has a network address. It does not check that the
receiving device is on the same network.
File integrity relies on LocalSend's TLS channel; we have not audited per-file hash checking.
