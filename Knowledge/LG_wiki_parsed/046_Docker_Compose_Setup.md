# Docker Compose Setup

Docker Compose Setup

Introduction

This documentation contains the step-by-step process for setting up a server environment tailored for AI projects. The setup includes the installation of rocky Linux, Docker, user setup, Docker Compose configuration, networking settings, and testing procedure. This guide ensures a smooth and systematic setup process for hosting AI projects efficiently.

1. Image Hosting

Host Docker images on Docker Hub for accessibility.

Steps:
Build Your Docker Image:
Build your Docker image locally using a Dockerfile. Replace front-studentname/image with your desired repository name on Docker Hub.
$ docker build -t front-studentname/image .

Tag Your Docker Image:
→ Tag your Docker image with the Docker Hub repository name.


$ docker tag front-studentname/image:latest front-studentname/image:latest
Log in to Docker Hub:
Log in to your Docker Hub account using the Docker CLI.
$ docker login


Push Your Docker Image to Docker Hub:
$ docker push front-studentname/image:latest

2. Directory Structure

Define directory structure for Docker Compose.
/var/container/project/
/var/container/project/volumes
/var/container/project/compose

Steps:
Create the Project Directory:
$ mkdir -p /var/container/project/{volumes,compose}
Navigate to the Project Directory:
$ cd /var/container/project
Verify the Directory Structure:
$ ls -l


You should see the volumes and compose directories listed.

Credit : Rafel Salgueiro