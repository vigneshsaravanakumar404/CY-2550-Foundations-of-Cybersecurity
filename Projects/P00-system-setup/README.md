# Project 0 — System Setup (VM + GitHub)
**Due:** 2026-09-11 (not graded) · **Score:** ungraded · **Topics:** VirtualBox, Ubuntu VM, GitHub, SSH

Canvas assignment: **System Setup** (no due date listed on Canvas, but the
handout says *"You are expected to have finished installing Ubuntu Linux by
this Friday"* — **Friday 2026-09-11**).

Platform: Windows 11 on Intel/AMD (AMD Ryzen 5 3600X), so the **VirtualBox**
track applies. The UTM track is Apple-Silicon only and does not apply here.

## Spec vs. what was built

| # | Handout requirement | Status | Actual |
|---|---------------------|--------|--------|
| 1 | Have a GitHub account | Done | `vigneshsaravanakumar404` |
| 2 | Repo named `cy2550`, **Private**, initialized with README | Name pending | Repo is private with a README; rename to `cy2550` still outstanding |
| 3 | Install VirtualBox | Done | 7.2.16 r174877, installed via winget (hash verified) |
| 3 | Download Ubuntu **26.04.1 LTS** desktop image | Done | `ISOs/ubuntu-26.04.1-desktop-amd64.iso` (local only, not tracked), SHA256 verified against Canonical |
| 3 | VM with **>= 2 GB RAM** (handout: 2-4 GB) | Done | 4096 MB |
| 3 | VM with **1-2 processors** | Done | 2 vCPU |
| 3 | VM with **>= 20 GB disk** | Done | 40 GB dynamically allocated (grows as used) |
| 3 | Type Linux / OS Ubuntu | Done | ostype `Ubuntu_64` -> displays "Ubuntu (64-bit)", matching the handout screenshot |
| 3 | Install Ubuntu into the VM | **Yours to do** | Interactive: you must choose the username and password |
| 3 | Remember username + password | **Yours to do** | No recovery path exists — write it down offline |

## Deliberate deviations from the handout

- **40 GB disk instead of 20 GB.** The handout sets 20 GB as a floor
  ("at least 20GB"). The disk is *dynamically allocated*, so it occupies only
  ~2 MB until actually used — the larger ceiling costs nothing now and avoids
  a painful resize later when P3 wordlists and P5 disk images arrive.
- **4 GB RAM instead of 2 GB.** Top of the handout's stated 2-4 GB range.
  The host has 16 GB, so this is comfortable.

## Host-specific caveat: Hyper-V

Docker Desktop's WSL2 backend keeps Hyper-V active, so VirtualBox runs on the
Hyper-V (NEM) backend rather than native AMD-V. Expect a **turtle icon** in the
VM status bar and a slower Ubuntu install than on bare metal. This was a
deliberate, reversible choice — see [`Notes/vm-setup.md`](../../Notes/vm-setup.md) for the one-line
rollback if the VM proves too slow.

## Reproducing the VM from scratch

Paths use forward slashes on purpose: in a Windows shell, `\$` is an escape
sequence and silently corrupts the path (this bit us once already).

```bash
NAME="cy2550-ubuntu"
VDI="<repo-root>/VMs/cy2550-ubuntu/cy2550-ubuntu.vdi"

VBoxManage createvm --name "$NAME" --ostype Ubuntu_64 --register \
  --basefolder "<repo-root>/VMs"
VBoxManage modifyvm "$NAME" --memory 4096 --cpus 2 --vram 128 \
  --graphicscontroller vmsvga --nic1 nat --boot1 dvd --boot2 disk \
  --clipboard-mode bidirectional --draganddrop bidirectional --rtc-use-utc on
VBoxManage createmedium disk --filename "$VDI" --size 40960 --format VDI
VBoxManage storagectl "$NAME" --name SATA --add sata --controller IntelAhci \
  --portcount 2 --bootable on
VBoxManage storageattach "$NAME" --storagectl SATA --port 0 --device 0 \
  --type hdd --medium "$VDI"
VBoxManage storagectl "$NAME" --name IDE --add ide --controller PIIX4
VBoxManage storageattach "$NAME" --storagectl IDE --port 1 --device 0 \
  --type dvddrive --medium "<repo-root>/ISOs/ubuntu-26.04.1-desktop-amd64.iso"
```

## After Ubuntu is installed

1. Install Guest Additions (shared clipboard, proper screen resizing):
   `sudo apt update && sudo apt install -y virtualbox-guest-additions-iso`
   or use Devices -> Insert Guest Additions CD image.
2. Take a snapshot named `clean-install` **before** starting any project. It
   lets you redo a project from scratch when drilling for practicals.
3. Confirm the basics the course expects: `ssh`, `scp`, `ps`, `kill`, `tar`,
   and an editor (`vim` or `emacs`).


| File | What it is |
|---|---|
| [`handout.md`](handout.md) | Canvas "System Setup" handout |
| [`handout/figure-1.png`](handout/figure-1.png) | Figure from the handout |

The portable setup guide is [`SETUP.md`](../../SETUP.md); the per-machine log is [`Notes/vm-setup.md`](../../Notes/vm-setup.md).
