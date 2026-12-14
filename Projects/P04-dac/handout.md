# Project 4: Discretionary Access Control

> Copied from Canvas (CY 2550, Fall 2026). Course-staff text; links point to the original Canvas/course resources.

## Canvas assignment: Project 4: Discretionary Access Control

Due: 2026-11-10 · Points: 75.0 · [Canvas link](https://northeastern.instructure.com/courses/261778/assignments/3538814)

### **Step 1: Accessing the Server**

Log in using SSH:

```
ssh <username>@10.201.9.192
```

Make sure you are on the Khoury VPN or Northeastern Wi-Fi.

#### **Retrieving Your Credentials**

1.  Visit [this link ](https://github.com/cy2550repo/cy2550/tree/main/Project4)to obtain your login credentials.

2.  Search for your email address in the file. The long string following `<your email>:` is your password.

3. Your username is the part of your email **before** the `@` symbol. For example, if your email is `hs.wang@northeastern.edu`, then your username would be `hs.wang`.

**Important:** Use only your own account. Flags are unique to each student. Using another student's flag will result in a **zero** for the assignment.

---

### **Step 2: Finding the Flags**

Within your **home directory**, you will find **fifteen level directories**. Your objective is to locate a flag in each directory.

-  Submit both **the flags** and **screenshots** of your method for finding them. **We expect the screenshots to detail the entire process for finding the flag.**

-  Flags follow the format `CY2550_FLAG_LEVELn{<32 characters>}`, where **n** represents the level number.

### **Hints**

##### **Level 1: Basic File Access**

-  Why can't you read the file?

- **Relevant commands:** `chmod`.

##### **Level 2: Permission Issues**

-  A more complex access control challenge.

-  **Relevant topics:** Permission bits, Command injection.

-  **Relevant commands:** `./<executable name>`.

##### **Level 3: Group Issues**

-  The flag isn't accessible by you--who can access it?

-  **Relevant topics:** Permission bits.

-  **Relevant commands:** `chown, chgrp, chmod`.

##### **Level 4: Mailroom**

-  You've got mail!

-  **Relevant topics:** Permissions, Executables.

-  **Relevant commands:** `./<executable name>`.

##### **Level 5: Inspector**

-  What are you allowed to inspect?

- **Relevant topics: **Fine-grained privileges.
-  **Relevant commands:** `./<executable name>`.

##### **Level 6: Privileged Commands**

-  Which commands can this user run with elevated privileges, and what can those commands reveal about a file without opening it normally?

-  **Relevant topics:** Privilege escalation, `sudo` permissions, printable strings in files.

-  **Relevant commands:** `sudo`, `sudo -l`, `strings`.

##### **Level 7: Command Actions**

-  You are allowed to run a command with elevated privileges, but running it directly is not enough. How might you use one of that command’s actions to execute another command that reads the flag?

-  **Relevant topics:** Command execution, program actions, privilege escalation through allowed commands.

-  **Relevant commands:** `sudo`, `find`, `cat`.

- **Special syntax:** `-exec <command> {} \;`.

  - Look at the ACTIONS section of the `find` man page. Some actions allow find to execute other commands.

##### **Level 8: Hidden File Discovery**

-  The flag exists inside the directory, but it is not immediately visible. **Instead, the flag is inside a .txt file that begins with 4 digit number.** Can you search through the possible filenames efficiently?

-  **Relevant topics:** File enumeration, filename patterns, simple shell scripting.

-  **Relevant commands:** `cat`, `ls`.

##### **Level 9: Access Control**

-  One file is readable, one isn't—why?

-  **Relevant topics:** Access Control Lists.

-  **Relevant commands:** `getfacl`.

##### **Level 10: Group Permissions**

-  Who is able to read the flag?

-  **Relevant topics: **File permissions, groups.

-  **Relevant commands: **`sudo`, `sudo -l`, `chgrp`.

##### **Level 11: Editor**

-  What can you do with the executable file?

-  **Relevant topics:** Setuid, Nano, Read File

-  **Relevant commands:** `./<executable name>`, `nano`.

##### **Level 12: Which PATH**

-  The messenger binary runs as root — but how does it find the commands it needs? Can you place your own version of that command somewhere it gets found first?

-  **Relevant topics: **Setuid, $PATH hijacking, privilege escilation

-  **Relevant commands: **`sh`, `chmod`,`./<executable name>`, `PATH=`.

##### **Level 13: Cron job hijacking**

-  Someone misconfigured a Cron job (scheduled task execution) that may be doing something strange here. Can you figure out how to "fix it" so you own the process and root the box en route to owning the process?

-  **Relevant topics:** SUID behavior, script modification, privileged shell execution. cron job (you may want to check cron.d to see what's going on.)

-  **Relevant commands:** `./<executable name>`, `nano`, `cat`. bash -p (look this up!)

##### **Level 14: Sudo**

- You were given the ability to manage your sudo privileges, how can you read the flag?
- **Relevant topics: **Sudo rules, Permissions
- **Relevant commands: **`sudo -l`, `nano`, `./<executable name>`.

##### **Level 15: Copy Fail**

- This level is configured based on a recent CVE called Copy Fail (CVE-2026-31431). You will perform a local privilege escalation attack using the vulnerability within the Linux kernel.
- The README.txt has a guide for you to reference and follow.
- You will recreate the exploit and achieve LPE to read the flag file.
- It may be helpful to do some research to actually learn about waht the CVE is doing :)

---

### **Step 3: Submitting Your Work**

#### **Autograded Submission — 75 points**

1.  Create a directory named `project4` in your GitHub repository.

2. Inside `project4`, create a file named `email.txt` that contains your full Northeastern email address.
3.  Inside `project4`, create a file named `flags.txt` that contains your fifteen flags, each on a newline.

4.  Add, commit, and push your changes.

5.  Submit your GitHub repository to **“Project 4: Discretionary Access Control ”** on Gradescope.

6. **Check the autograder **and resubmit until you see the score you are hoping for!

#### **Screenshot Submission (Gradescope) — 100 points**

-  Submit all **screenshots** to **“Project 4: Discretionary Access Control - PDF/Images Submission”** on Gradescope.

-  **Screenshots should clearly show each step you took to retrieve each flag.**

---

### **Additional Notes**

-  Use Discord and Office Hours for questions, but do not share answers or post solutions.

-  Have fun exploring!
