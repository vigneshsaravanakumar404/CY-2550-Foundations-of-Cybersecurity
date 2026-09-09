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
