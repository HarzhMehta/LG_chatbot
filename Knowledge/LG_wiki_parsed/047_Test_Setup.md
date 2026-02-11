# Test Setup

Test Setup

Introduction

This documentation contains the step-by-step process for setting up a server environment tailored for AI projects. The setup includes the installation of rocky Linux, Docker, user setup, Docker Compose configuration, networking settings, and testing procedure. This guide ensures a smooth and systematic setup process for hosting AI projects efficiently.

Rocky Linux Installation Verification:

Boot the server machine from the installed rocky Linux.
Confirm that the hostname is set to docker-01.local.
Check if the IP address is correctly assigned with a high mask outside the DHCP range.
Log in with the root user and the secure password set during installation.
Verify that the partitions have been created according to the specified sizes.

System Packages and Repositories Update:

To comprehensively test the system packages and repositories update, you can follow these steps:

Initial State Verification: Check installed packages to ensure the system's initial state:
$ rpm -qa | sort


Repository Verification: Check if the EPEL repository is installed:
$ dnf list installed | grep epel-release

Update Repositories: Update the repositories without updating packages:
$ dnf makecache

Check for Updates: Check for available updates without applying them:
$ dnf check-update

Group Installation Verification: Check if the base package group is installed:
$ dnf group list

Package Cache Cleanup: Clean up the package cache:
$ dnf clean all

Final State Confirmation: Recheck installed packages to see if any updates were applied:
$ rpm -qa | sort

Docker Installation and Configuration:

Verify Docker installation by running:
$ dnf list installed | grep docker

Check Docker version:
$ docker --version

Ensure Docker service is running:
$ systemctl status docker

Verify Docker storage configuration:
$ cat /etc/docker/daemon.json

Ensure that "data-root": "/var/docker" is present.

Test Docker by running a sample container:
$ docker run hello-world

Host Docker Images on Docker Hub:

Ensure Docker Hub login is successful:
$ docker login

Check Docker images:
$ docker images

Push an image to Docker Hub:
$ docker push front-studentname/image:latest

Verify that the image is successfully hosted on Docker Hub.

Directory Structure for Docker Compose:

Navigate to the project directory and verify the directory structure:
$ cd /var/container/project
$ ls -l
Ensure that the volumes and compose directories are created.

Credit : Rafel Salgueiro