# System Setup

> Copied from Canvas (CY 2550, Fall 2026). Course-staff text; links point to the original Canvas/course resources.

## Canvas assignment: System Setup

Due: no due date · Points: 0.0 · [Canvas link](https://northeastern.instructure.com/courses/261778/assignments/3495729)

#### **Description and Deliverables**

This class has projects that require the use of the command line. Since different OS's have different command-line environments, we will use Ubuntu Linux OS as a concrete example for the whole class. When we provide examples in the future, or when students ask us to help debug problems, we will assume that everything is being done on Ubuntu Linux. Even if you already have a bash command line (e.g., you use Linux, own a Mac, or have installed WSL on Windows 10/11) for this project, we ask that everyone complete the following steps in full. Later on, if you want to use your command line, so be it.

**You are expected to have finished installing Ubuntu Linux by this Friday**. Meanwhile, we will begin Linux tutorials and post the first project on Linux Commands** this weekend. **

First, install a virtual machine hypervisor (VirtualBox or UTM) that runs Ubuntu. Here are a few links to download and install them:

1. For Apple silicon Mac computers: UTM ([https://docs.getutm.app/installation/macos](https://docs.getutm.app/installation/macos)), please download from GitHub, do not use the app store, it'll ask for payment.

2. For Intel computers: [Virtual Box download.](https://www.virtualbox.org/wiki/Downloads)

#### **Steps to Complete The Task**

1. If you don’t already have an account on Github, you will need to get one. You can sign up for one at Github.
2. Create a new Git repository in your GitHub account to hold all your CY 2550 project files throughout the semester. This repository is also how you will turn in projects. Click on "Create a Repository" in your GitHub account. Name your repository "cy2550", set the visibility level to Private, and select "Initialize repository with README." Click "Create project." You should see a GitHub repository page now
3. **If you are running Windows, follow the instructions below**:

  - If you are using a Mac, **please skip to 4** (Click on the Apple icon and click on About this computer to check if your processor is Apple M1)
  - Install Virtual Box on your computer from here: [Virtual Box](https://www.virtualbox.org/wiki/Downloads)
  - Download a[ Ubuntu 26.04.1 LTS](https://ubuntu.com/download/desktop) image.
  - Open Virtual Box and create a new Virtual Machine (VM). Make sure to allocate at least 2GB of RAM and 20GB of disk space to the new VM.
  - Open your virtual box, and you should see something like the image below
![image-7b4850e5-97e5-4216-a9b2-b5eaaf05c7fc.png](handout/figure-1.png)
  - Click on New and give it a name of your choice, in the ISO image box, click the down arrow and attach the image you just downloaded.
  - Make sure the type shows Linux and the OS says Ubuntu, then click next
  - Allocate 2-4 GM of RAM and 1-2 processors. If you have more than one processor then click next
  - Disk size: you will need to allocate at least 20GB of disk space. Click next and finish.
  - Install Ubuntu into your new VM. Follow the prompts to complete the installation of Ubuntu into the VM (here is a tutorial video if you need it: [Virtual Box Ubuntu installation for Windows](https://www.youtube.com/watch?v=8uYjoBh21IU)
  - You should be able to start the VM and log in to see Ubuntu; please remember your username, name, credentials, and password; **there is no way to recover forgotten passwords.**

4. **If you use older (Intel) Macs, the installation is straightforward, like Windows. Install Virtual Box and then follow the instructions above. If you are using Apple Silicon M1/M2/M3/M4 Macs, please follow the instructions below: **

1. Proceed to the official UTM website and download UTM here: [UTM Download](https://mac.getutm.app/)
2. Extract the package and install UTM. Remember to unlock your device if needed to avoid privilege-related errors.
3. Download the Ubuntu Server (not Desktop) Image here: [Ubuntu Server Download](https://ubuntu.com/download/server/arm).
4. Follow the tutorial for installation here: [Youtube Tutorial on UTM Ubuntu Installation](https://www.youtube.com/watch?v=rRbC8N9Hc6s) or [MAC Tutorial for Linux](https://www.youtube.com/watch?v=LJo9EUwXiHo)
5. Use UTM, boot into Ubuntu after installation, and test it out.
