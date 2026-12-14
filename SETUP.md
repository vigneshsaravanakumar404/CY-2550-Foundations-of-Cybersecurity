# SETUP.md — reproducing this environment on any machine

Read this first if you are an assistant opening this repo on a new computer.
It is the portable counterpart to `Notes/vm-setup.md`, which records what was
done on one specific desktop.

## What is and isn't in this repo

Tracked: notes, lecture slides, project write-ups, scripts, configs. The
largest tracked files are the course-provided P3 wordlist (~48 MB) and a few
lecture slide decks (up to ~19 MB); everything else is small.

**Deliberately absent** (see `.gitignore`), because these are multi-GB or
secret, and must be re-obtained locally on each machine:

| Absent | Where it goes | How to get it |
|--------|---------------|---------------|
| Ubuntu ISO | `ISOs/` | Download per the table below, verify SHA256 |
| VM disks / snapshots | `VMs/` | Recreate with the commands below |
| Keys, `.env`, wordlists, packet captures, disk images | various | Never commit; regenerate or re-download |

A fresh clone therefore gives you the *instructions and history*, not the VM.
That is intentional — GitHub rejects files over 100 MB.

## Course requirement (source of truth)

From the Canvas **System Setup** handout for CY2550, Fall 2026:

- A GitHub repo named **`cy2550`**, visibility **Private**, initialized with a README.
- A hypervisor running **Ubuntu 26.04.1 LTS**.
- VM sized at **>= 2 GB RAM** (handout says 2-4 GB), **1-2 processors**, **>= 20 GB disk**.
- Type must show **Linux**, OS **Ubuntu**.
- Ubuntu actually installed and bootable; **remember your username and password —
  there is no recovery path.**

The handout gives two tracks: VirtualBox for Intel/AMD, UTM for Apple Silicon.
It does **not** cover Windows-on-ARM; that row below is our own analysis.

## Platform matrix

| Host | Hypervisor | Ubuntu image | Status |
|------|-----------|--------------|--------|
| **Windows x86-64** | VirtualBox | `ubuntu-26.04.1-desktop-amd64.iso` | Handout-supported. This is the desktop setup. |
| **Intel Mac** | VirtualBox | `ubuntu-26.04.1-desktop-amd64.iso` | Handout-supported. |
| **Apple Silicon** | UTM, installed from GitHub rather than the App Store, where the build is paid | `ubuntu-26.04.1-live-server-arm64.iso` | Handout-supported; it specifies Server, not Desktop. |
| **Windows on ARM** | **Not VirtualBox** — see below | `ubuntu-26.04.1-desktop-arm64.iso` | Not covered by the handout. Read the caveat. |

### Windows-on-ARM caveat

Oracle ships **no VirtualBox host build for Windows on ARM**, and an amd64 ISO
will not boot on an ARM host. Options, best first:

1. **Hyper-V** — built into Windows 11 **Pro/Enterprise** on ARM, and runs
   arm64 guests natively. Check the edition first with `winver`. **Windows 11
   Home does not include Hyper-V**, so this option disappears on Home.
2. **WSL2 + Ubuntu (arm64)** — `wsl --install -d Ubuntu-26.04`. Fully adequate
   for the CLI skills the course actually drills: ssh, scp, shell scripts,
   ps/kill, tar, vim. But it is *not* a VM, and the handout explicitly says to
   build the VM even if you already have WSL. Treat it as a stopgap, and tell a
   TA you are using it before relying on it for a graded project.
3. Ask the course staff. Windows-ARM isn't in the handout, so the fair move is
   to ask rather than improvise on a graded submission.

**This was actually executed** on the Surface (Snapdragon X, Windows 11 Home
ARM64) — option 1 was unavailable on Home, so option 2 is the live setup. See
`Notes/vm-setup.md` for that host's log.

#### Gotcha: `REGDB_E_CLASSNOTREG` on a fresh ARM64 machine

On a clean Windows 11 ARM64 install, `wsl --install` can fail with:

```
wsl: WSL installation appears to be corrupted
(Error code: Wsl/CallMsi/Install/REGDB_E_CLASSNOTREG)
Press any key to repair WSL, or CTRL-C to cancel.
```

**Do not bother with the repair prompt, re-registering the package, or
`wsl --update`.** None of them can work. Windows pre-provisions only a ~6.6 MB
*bootstrap stub* of WSL, whose only job is to MSI-install the real ~245 MB
payload on first run. When that bootstrap fails, there is no `wslservice.exe`
on disk, so the COM class it registers does not exist — hence "class not
registered". You cannot re-register something that was never installed.

Confirm the diagnosis (a real package has 40+ files and is ~150 MB+):

```powershell
$p = Get-AppxPackage -Name MicrosoftCorporationII.WindowsSubsystemForLinux
Get-ChildItem $p.InstallLocation -Recurse -File | Measure-Object Length -Sum
Get-Service | Where-Object { $_.Name -match 'wsl|lxss' }   # blank = no WSL service
```

Fix — install the real payload directly, bypassing the stub. Get the current
`arm64.msi` from the official `microsoft/WSL` releases, verify it, install it:

```powershell
(Invoke-RestMethod 'https://api.github.com/repos/microsoft/WSL/releases/latest' `
  -Headers @{'User-Agent'='ps'}).assets | Select-Object name,browser_download_url
```

```powershell
Get-AuthenticodeSignature .\wsl.<version>.arm64.msi | Select-Object Status,SignerCertificate
# expect Status=Valid, Signer CN=Microsoft Corporation
```

```powershell
msiexec /i "<full path>\wsl.<version>.arm64.msi" /passive   # needs Administrator
```

Then `wsl --version` responds and `wsl --install -d Ubuntu-26.04` works. Enabling
the `Microsoft-Windows-Subsystem-Linux` and `VirtualMachinePlatform` optional
features (plus a reboot) is still required, but is **not sufficient** on its own.

## Download and verify the image

Always verify the checksum. This is a security course, and a truncated 6 GB
download fails in confusing ways partway through the install.

```bash
# x86-64 desktop (6.18 GB)
curl -L -C - -o "ISOs/ubuntu-26.04.1-desktop-amd64.iso" \
  "https://mirror.us.leaseweb.net/ubuntu-releases/26.04/ubuntu-26.04.1-desktop-amd64.iso"
```

```bash
# arm64 desktop
curl -L -C - -o "ISOs/ubuntu-26.04.1-desktop-arm64.iso" \
  "https://cdimage.ubuntu.com/releases/26.04/release/ubuntu-26.04.1-desktop-arm64.iso"
```

Expected SHA256, from Canonical's signed `SHA256SUMS`:

```
601e30fbf5d97759367c632e2c33630665039b7e2158fd068403da3ccf1bda1f  ubuntu-26.04.1-desktop-amd64.iso
c54d196489d3c867975fb3bbb72ca52ec2e137456e305481f81096304e4d2517  ubuntu-26.04.1-desktop-arm64.iso
af78753c94b924c85c4964c670692a853f7c80299a4064e317edad95462e3168  ubuntu-26.04.1-live-server-arm64.iso
```

Check it on Linux or Git Bash:

```bash
sha256sum "ISOs/ubuntu-26.04.1-desktop-amd64.iso"
```

Or on Windows:

```powershell
Get-FileHash "ISOs\ubuntu-26.04.1-desktop-amd64.iso" -Algorithm SHA256
```

`releases.ubuntu.com` throttled to roughly 1.7 MB/s from Boston, while the
Leaseweb mirror sustained 6-17 MB/s. Benchmark before committing to a slow
mirror, and always pass `-C -` so an interrupted transfer resumes rather than
restarting from zero.

## Keep everything off the OS drive

Do this **before** creating any VM, or VirtualBox will default to
`~/VirtualBox VMs` on the system drive:

```bash
VBoxManage setproperty machinefolder "<repo-root>/VMs"
VBoxManage list systemproperties | grep -i "default machine folder"
```

Snapshots and VM logs live inside the machine folder, so this single setting
keeps all bulk data on the chosen drive. VirtualBox's own global config stays in
`~/.VirtualBox`, but that is only about 30 KB.

## Create the VM (VirtualBox, x86-64)

```bash
NAME="cy2550-ubuntu"
ROOT="<repo-root>"                 # adjust to wherever this repo is cloned
VDI="$ROOT/VMs/$NAME/$NAME.vdi"
ISO="$ROOT/ISOs/ubuntu-26.04.1-desktop-amd64.iso"

VBoxManage createvm --name "$NAME" --ostype Ubuntu_64 --register --basefolder "$ROOT/VMs"
VBoxManage modifyvm "$NAME" --memory 4096 --cpus 2 --vram 128 \
  --graphicscontroller vmsvga --nic1 nat --boot1 dvd --boot2 disk \
  --clipboard-mode bidirectional --draganddrop bidirectional --rtc-use-utc on
VBoxManage createmedium disk --filename "$VDI" --size 40960 --format VDI --variant Standard
VBoxManage storagectl "$NAME" --name SATA --add sata --controller IntelAhci --portcount 2 --bootable on
VBoxManage storageattach "$NAME" --storagectl SATA --port 0 --device 0 --type hdd --medium "$VDI"
VBoxManage storagectl "$NAME" --name IDE --add ide --controller PIIX4
VBoxManage storageattach "$NAME" --storagectl IDE --port 1 --device 0 --type dvddrive --medium "$ISO"
VBoxManage startvm "$NAME"
```

Sizing rationale: 4096 MB is the top of the handout's 2-4 GB range. The 40 GB
disk exceeds the 20 GB floor but is **dynamically allocated**, so it occupies
about 2 MB until actually used. The headroom avoids a painful resize when P3
wordlists and P5 disk images arrive.

## Two gotchas that cost real time

1. **Backslashes before `$` in shell paths.** Writing `"$DIR\\$NAME\\$NAME.vdi"`
   can collapse to `\$NAME`, a literal `$NAME`, silently creating a file called
   `VMs$NAME$NAME.vdi` in the wrong directory. **Use forward slashes** in paths
   passed to `VBoxManage`; it accepts them on Windows. The same trap applies to
   `~/.gitconfig`, where a literal backslash produces `fatal: bad config line`.

2. **Hyper-V steals hardware virtualization.** If Docker Desktop, WSL2, or any
   Hyper-V feature is enabled, VirtualBox silently falls back to a slower
   backend. Detect it:

   ```bash
   VBoxManage list hostinfo | grep -E "unrestricted guest|nested HW"
   ```

   Both reading `no` on a CPU that supports them means Hyper-V holds the CPU.
   You will also see a **turtle icon** in the VM status bar. It still works, just
   slower. To reclaim full speed — this breaks Docker Desktop until reversed,
   needs Administrator, and requires a reboot each way:

   ```powershell
   bcdedit /set hypervisorlaunchtype off    # use 'auto' to restore
   ```

## After Ubuntu is installed

1. Install Guest Additions for shared clipboard and sane screen resizing:
   Devices -> Insert Guest Additions CD image, then run the installer in the guest.
2. **Snapshot it immediately**, before any project work:

   ```bash
   VBoxManage snapshot cy2550-ubuntu take "clean-install" \
     --description "Fresh Ubuntu 26.04.1, Guest Additions installed"
   ```

   This lets you redo any project from a clean state, which is worth a lot when
   drilling for practicals — 30% of the grade, proctored, no makeups.
3. Sanity-check the tools the course assumes: `ssh`, `scp`, `ps`, `kill`, `tar`,
   and `vim` or `emacs`.
4. Record the VM username and password somewhere offline. There is no recovery.

## Verification checklist

```bash
VBoxManage showvminfo cy2550-ubuntu --machinereadable | grep -E '^(name|ostype|memory|cpus)=|^"SATA-0-0"|^"IDE-1-0"'
```

Expect `ostype="Ubuntu (64-bit)"`, `memory=4096`, `cpus=2`, the SATA port
pointing at a `.vdi` **inside this repo's `VMs/`**, and the IDE port holding the
ISO. Then confirm the repo is still free of bulk files:

```bash
git status --short          # should not list any .iso or .vdi
git check-ignore -v ISOs/*.iso
```
