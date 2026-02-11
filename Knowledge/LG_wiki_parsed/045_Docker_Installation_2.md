# Docker Installation

Docker Installation

Introduction

This documentation contains the step-by-step process for setting up a server environment tailored for AI projects. The setup includes the installation of rocky Linux, Docker, user setup, Docker Compose configuration, networking settings, and testing procedure. This guide ensures a smooth and systematic setup process for hosting AI projects efficiently.

1. Docker Installation

Install Docker for containerization.

Steps:
In the terminal put the next commands:
$ dnf -y install docker

2. Configuration

Configure Docker to use /var for storage.

Steps:
To configure Docker to use /var for storage, you need to adjust Docker's configuration file.
Typically, this file is located at /etc/docker/daemon.json. If the file doesn't exist, you can create it.
Below are the steps to configure Docker to use /var for storage:

Edit the Docker configuration file /etc/docker/daemon.json:

$ nano /etc/docker/daemon.json

If the file or folder doesn't exist, create it.

Add the following JSON configuration to specify the storage driver and location:
{"data-root":"/var/docker"}


This configuration specifies that Docker should use /var/docker as the root directory for its data (such as images, containers, and volumes).

Save the file and exit the text editor.

Now, Docker will use /var/docker as the storage location for its data.

Regarding the user setup and username guidelines:

User Setup and Guidelines for Usernames:
Establishing guidelines for usernames is crucial for maintaining consistency and security within a system. Here's an example of guidelines for usernames:

→ It has to be all lowercase.
→ It has to have no spaces.

Example:
→ Valid usernames: johndoe, alice, bobsmith
→ Invalid usernames: JohnDoe (contains uppercase characters)

These guidelines ensure that usernames are easy to remember, type, and manage while maintaining security and consistency within the system.

Credit : Rafel Salgueiro