# Installation guide

**Warning:** installation has had only one test, in an emulated BIOS PC without encryption. Do not use build 6 or earlier: their installers have faults. Use a virtual machine, or a spare computer with nothing on it you need.

## What you need
- A 64-bit Intel or AMD computer or VM.
- 2 GiB RAM (the tested amount) and, as a suggestion, a 20 GiB disk.
- For USB: a stick of 4 GB or more.

## 1. Download and check
Download `thryvex.img` and `thryvex.img.sha256` from the Releases page into one folder.

- Linux: `sha256sum -c thryvex.img.sha256`
- Windows (PowerShell): `Get-FileHash thryvex.img` and compare with the text in the `.sha256` file.

## 2. Start it

**VirtualBox:** make a copy named `thryvex.iso`. Create a VM of type *Linux / Debian (64-bit)* with 2048 MB RAM
and a new 20 GB disk. Attach the copy as its optical disk and start.

**VMware:** make a copy named `thryvex.iso`, create a Debian 64-bit VM, and choose the copy as the installer disc.

**USB stick on Windows:** use Rufus or balenaEtcher and select `thryvex.img`. This erases the stick.

**USB stick on Linux:** find the stick with `lsblk`, then
`sudo dd if=thryvex.img of=/dev/sdX bs=4M status=progress conv=fsync`. The wrong `sdX` erases the wrong drive.

On a real computer, turn Secure Boot off (it is untested), then pick the USB stick in the boot menu.

## 3. Boot
At the menu, choose **Live system (amd64)** and press Enter. The desktop opens without a password.
If you are asked for one, the live user is `thryvex` and the password is `live`.

## 4. Install
1. Click **Install Thryvex** on the panel. Once installed, sign in on the graphical screen with the account you create here.
2. Choose language, location and time zone, then keyboard.
3. Choose the disk. *Erase disk* deletes everything on it. Tick encryption if you want it.
4. Enter your name, user name, computer name and password.
5. Check the summary, install, restart and remove the disc or stick.

## Shortcuts
Super+Space apps, Super+Enter terminal, Super+E files, Super+L lock, Super+1..4 workspaces, Print screenshot.

## Problems
Open an issue with what you did, what you saw, and the computer or VM you used.
