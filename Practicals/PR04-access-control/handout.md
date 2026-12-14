# Practical 4

> Copied from Canvas (CY 2550, Fall 2026). Course-staff text; links point to the original Canvas/course resources.

## Canvas assignment: Practical 04

Due: 2026-11-17 · Points: 13.0 · [Canvas link](https://northeastern.instructure.com/courses/261778/assignments/3546569)

### The credentials: [creds_p4.txt](https://northeastern.instructure.com/courses/261778/files/45333157) <!-- per-student practical credentials (not included) -->

SSH into: 10.201.9.36

### How to submit

 

1. Open your answer file:

```
nano ~/practical4b/answers.txt

```

2. Paste each flag next to its level, like this:

```
L1: CY2550_PRAC4B_L1_{...}

```

3. Save with **Ctrl+O** then **Enter**, and exit with **Ctrl+X**.

There's no checker, so copy the whole flag, from `CY2550` at the start to the `}` at the end.

### Tips

 

- Start each level with `ls -la` to see who owns each file and what its permissions are.
- "Permission denied" is expected. It's a clue about what's blocking you.
- If `sudo -l` lists a command for you, type it exactly as shown, including the full path to the file.
- You can't create files inside the level folders. If you need to make a file, make it in your home folder (`~`).
- Stuck, or think something is broken? Raise your hand.

---

### The levels

 

#### Level 1 (4 pts) — `~/practical4b/level1/`

 

You own `memo.txt`, but you can't open it. Look at its permissions. What's missing, and who is allowed to fix that?

#### Level 2 (5 pts) — `~/practical4b/level2/`

 

The flag is in `safe/classified.txt`, but you aren't allowed into `safe/`.

The `viewer` program prints a file you name. It only opens files inside this level's folder:

```
./viewer <file>

```

Look closely at `viewer`'s permissions. Which user does `viewer` run as, and is that user allowed into `safe/`?

#### Level 3 (6 pts) — `~/practical4b/level3/`

 

Only root can read `archive.txt`, yet the `probe` program can read it. `probe` isn't setuid (there's no `s` in its permissions), so something else is giving it extra power.

Linux can give one program a single, specific privilege, called a *capability*, without making it run as root. `ls -la` doesn't show capabilities. Find the command that does.

#### Level 4 (5 pts) — `~/practical4b/level4/`

 

`record.txt` belongs to root, so you can't read it. You've been allowed to run one command as root. To see what it is, run:

```
sudo -l

```

Lots of everyday tools read files. What can one of them show you when it runs as root?

#### Level 5 (5 pts) — `~/practical4b/level5/`

 

`strongbox.txt`'s permissions let everyone else read it, but not you.

**How to read it:** in `ls -la`, skip the first character. The next nine are three sets of three: owner, then group, then everyone else. For example, `-rw----r--` means the owner can read and write (`rw-`), the group can do nothing (`---`), and everyone else can read (`r--`).

Linux asks, in order: are you the owner? Are you in the file's group? It uses the set for the first "yes" and stops. Only if both answers are "no" does it use the everyone-else set.

**Step by step:**

1. Run `ls -la` and note `strongbox.txt`'s owner, group and permissions.
2. Run `id` to see your groups. If you're in `strongbox.txt`'s group, Linux uses the group set, which gives you nothing.
3. Run `sudo -l`. One allowed command changes the file's group (`chgrp`). Switching it to a group you're not in makes Linux use the everyone-else set instead. Type the command exactly as shown.
4. Read the file.

#### Level 6 (6 pts) — `~/practical4b/level6/`

 

`flag.txt` belongs to root. Run `sudo -l` to find a program you can run as root.

That program reads a settings file from your home folder when it starts, and the settings decide which file it opens and prints. Because it runs as root, it can open files you can't.

**Step by step:**

1. Run the program once with `sudo` (`sudo -l` shows its full path) and look at what it prints.
2. Read `example.conf` in this folder. Its first lines say what your settings file must be called and where it goes.
3. Copy `example.conf` to that name in your home folder (`~`). Then edit your copy (`nano` works) so the setting holds the full path of `flag.txt`. Run `pwd` in this folder to get the path.
4. Run the program with `sudo` again.

#### Level 7 (5 pts) — `~/practical4b/level7/`

 

Going by its normal permissions, you should be able to read `summary.txt`, but you can't.

Linux has a second, more detailed set of permissions called an *access control list* (ACL). In `ls -la`, a `+` at the end of the permissions means the file has one. An ACL can name a single user and take away their access, even when the normal permissions would allow it.

**Step by step:**

1. Show the file's ACL with `getfacl summary.txt`. Find the line that names your username; `---` there means no access at all.
2. Run `sudo -l`. One allowed command uses `setfacl -x`, which removes an ACL entry. Type it exactly as `sudo -l` shows it, full path and all.
3. Run `getfacl` again to check your line is gone, then read the file.

#### Level 8 (5 pts, extra credit) — `~/practical4b/level8/`

 

You can't read `flag.txt`, but `courier` runs as the account that owns it (look for the `s` in `courier`'s permissions). `courier` starts another program using just its name. To see which one, run:

```
strings ./courier

```

When a program is started by name, Linux looks for it in each folder listed in your `PATH` variable, in order. What if a folder you control came first?

#### Level 9 (6 pts, extra credit) — `~/practical4b/level9/`

 

The flag is in a file inside `locker/`. You can go into `locker/`, but you can't list what's in it.

On a folder, `r` lets you list its contents, and `x` lets you go in and open files whose names you know. The flag file's name is a 4-digit number, such as `1234.txt`. `hint.sh` is a starting point for a script that tries the names one by one.

Points Dist:

|  Level |  Points |  Type |
|---|---|---|
|  L1 |  1 |  Graded |
|  L2 |  2 |  Graded |
|  L3 |  2 |  Graded |
|  L4 |  2 |  Graded |
|  L5 |  2 |  Graded |
|  L6 |  2 |  Graded |
|  L7 |  2 |  Graded |
|  **Total** |  **13** |   |
|  L8 |  2 |  Extra credit |
|  L9 |  2 |  Extra credit |

## Canvas page: Practical 4 Practice

[Canvas link](https://northeastern.instructure.com/courses/261778/pages/practical-4-practice)

The practice server is the same server as practice server 3: **10.201.8.150 The credentials are: **[all-slips-1.txt](https://northeastern.instructure.com/courses/261778/files/45251384) <!-- per-student practice-server credentials (not included) -->
