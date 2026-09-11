# VM + host setup log — CY2550

Keep this log current. The syllabus warns that submitting work without
showing proof of your steps earns "partial points at best and zero at worst,"
so a written record of what you ran is part of the deliverable, not overhead.

## Host

| Item        | Value                                              |
|-------------|----------------------------------------------------|
| CPU         | AMD Ryzen 5 3600X, 6 cores / 12 threads            |
| RAM         | 16 GB                                              |
| Course disk | E: — Crucial CT525MX300SSD4, 489 GB, NTFS, own disk |
| Other disks | C: ~133 GB free (OS), D: 1.68 TB free (HDD)        |
| Windows     | 11 Home, 10.0.26200                                |

## Decision: VirtualBox alongside Hyper-V

Docker Desktop runs a WSL2 backend, so Hyper-V owns the hardware
virtualization layer. Chose to keep Docker and accept VirtualBox running on
the Hyper-V (NEM) backend — reversible, and nothing breaks.

Confirmed VirtualBox is in Hyper-V mode, not native. `VBoxManage list hostinfo`
reports:

    Processor supports unrestricted guest:     no
    Processor supports nested HW virtualization: no

On a bare-metal Ryzen 3600X both would read `yes`. Seeing `no` is the
signature of Hyper-V having claimed the CPU. A **turtle icon** in the VM
status bar means the same thing.

If the VM turns out too slow, the reversal is:

```powershell
# Run as Administrator, then reboot. Breaks Docker Desktop until re-enabled.
bcdedit /set hypervisorlaunchtype off
```

Re-enable with `bcdedit /set hypervisorlaunchtype auto` + reboot.

## Steps completed

1. Installed VirtualBox 7.2.16 (r174877) via winget:

   ```powershell
   winget install --id Oracle.VirtualBox --exact
   ```

   Installer hash verified by winget against Oracle's
   `download.virtualbox.org` build. Pulled `Microsoft.VCRedist.2015+.x64`
   as a dependency.

2. Redirected the default machine folder onto the course SSD so VM disks
   and snapshots never touch C::

   ```bash
   VBoxManage setproperty machinefolder "<repo-root>\VMs"
   ```

   Verified with `VBoxManage list systemproperties`:

       Default machine folder:  <repo-root>\VMs

3. Appended `C:\Program Files\Oracle\VirtualBox` to the **user** PATH so
   `VBoxManage` is callable from any shell. Open a new terminal to pick it up.

## Not done yet — needs the Project 0 spec

- **Guest OS image.** Not downloaded. Older CY2550 offerings (2020–21, under
  different professors) used Ubuntu 20.04 Desktop with 2–4 GB RAM and
  10–20 GB disk, but this semester's P0 is "Bicycle World," which suggests a
  course-provided `.ova`. Do not guess — read the spec first.
- **Extension Pack.** Not installed; it needs its own license acceptance
  (free for personal/educational use). Adds USB 2.0/3.0 passthrough and RDP.
  Install only if a project needs USB passthrough.
- **Guest Additions.** Install inside the guest after the OS is up. Gives
  shared clipboard, shared folders, and proper screen resizing.

## Gotchas worth remembering

- Snapshot the VM before every project. Cheap insurance, and it lets you
  redo a project from a clean state when studying for practicals.
- Gradescope's autograder is strict about paths, filenames, and
  capitalization. Wait for a score before closing the tab.
- Do not put the VM on C:. Only ~133 GB free there.

---

# Second host — Surface (Windows on ARM)

Set up 2026-09-11 so coursework is portable off the desktop. This host runs a
**different stack**, for reasons that are forced rather than chosen.

| Item     | Value                                            |
|----------|--------------------------------------------------|
| CPU      | Snapdragon X 10-core X1P64100 @ 3.40 GHz         |
| Arch     | **ARM64** (`PROCESSOR_ARCHITECTURE=ARM64`)       |
| Windows  | 11 **Home** (EditionID `Core`), 10.0.26200.9445  |
| Disk     | C: only — 92.5 GB free of ~236 GB                |

## Decision: WSL2, because the alternatives do not exist here

Both VM routes are closed on this machine, and neither is a preference:

- **VirtualBox** — Oracle ships no ARM64 Windows host build. Also, the
  desktop's VM is an **amd64** guest, so copying `cy2550-ubuntu.vdi` over was
  never an option; an amd64 image will not boot on an ARM host.
- **Hyper-V** — requires Windows 11 Pro. This is **Home**. Confirmed via
  EditionID `Core`, not just `winver`.

Also evaluated and rejected: **RDP to the desktop.** Windows 11 Home cannot
*host* an RDP session (Pro-only feature), so it would need a third-party tool,
and it would make every lab depend on the desktop being powered on and
reachable. Bad trade for a semester of offline practical drilling.

That leaves WSL2. It is also the best fit for the stated goal of a small
footprint — see the comparison below.

## The install fought back: `REGDB_E_CLASSNOTREG`

`wsl --install -d Ubuntu` failed with
`Wsl/CallMsi/Install/REGDB_E_CLASSNOTREG` ("WSL installation appears to be
corrupted"). Three things that did **not** fix it, and should not be retried:

1. The interactive "Press any key to repair WSL" prompt.
2. Enabling the `Microsoft-Windows-Subsystem-Linux` and `VirtualMachinePlatform`
   optional features via DISM + reboot. (Necessary, but not sufficient.)
3. `Add-AppxPackage -Register` to re-register the WSL app package.

**Root cause.** Windows pre-provisions only a **6.63 MB bootstrap stub** of
WSL — the install directory held `wsl.exe` and metadata, and nothing else. The
real payload (`wslservice.exe`, kernel, `system.vhd`) was never downloaded, so
no WSL service existed to register the COM class. The stub's one job is to
MSI-install that payload, and that step is what was failing. Re-registering
cannot conjure a binary that is not on disk.

Two diagnostics that made it obvious:

```powershell
Get-Service | Where-Object { $_.Name -match 'wsl|lxss' }    # empty
(Get-ChildItem $pkgInstallLocation -Recurse -File | Measure-Object Length -Sum).Sum / 1MB   # 6.63
```

**Fix.** Install the payload directly from Microsoft's official release,
skipping the broken bootstrap. Signature verified before running it —
`Status: Valid`, `CN=Microsoft Corporation`:

```powershell
msiexec /i "wsl.2.7.13.0.arm64.msi" /passive     # 245 MB, needs Administrator
```

Then `wsl --version` responded immediately, and the distro installed normally.

## Verified end state

```
WSL            2.7.13.0, kernel 6.18.33.2-microsoft-standard-WSL2
Distro         Ubuntu-26.04   Version: 2   (State idles to "Stopped" — normal)
Arch           aarch64  (native ARM, not emulated)
Release        Ubuntu 26.04 LTS (Resolute Raccoon)
User           vignesh  uid=1000, member of sudo (gid 27)
HOME           /home/student
Tools          ssh scp ps kill tar vim git nano  — all present
```

## Footprint: the reason this is arguably better here

| | Desktop (VirtualBox) | Surface (WSL2) |
|---|---|---|
| Guest disk | 40 GB virtual | **1.51 GB actual** |
| Install media | 6.18 GB ISO retained | none retained |
| Boot | full VM boot | ~1 s |

The 26.04 LTS guest matches the handout's required version on both machines.

## Caveat to raise with a TA

The handout covers VirtualBox (Intel/AMD) and UTM (Apple Silicon). It does not
cover **Windows on ARM**, and it explicitly says to build the VM *even if you
already have WSL*. WSL2 is not strictly a VM. It covers every CLI skill the
course drills, but flag it to a TA before relying on it for a graded project —
the honest framing is that Hyper-V and VirtualBox are both genuinely
unavailable on Windows 11 Home / ARM64, not that WSL was more convenient.
