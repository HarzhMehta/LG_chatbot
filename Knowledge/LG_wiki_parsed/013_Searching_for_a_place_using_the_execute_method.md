# Searching for a place using the execute method

Searching for a place using the execute method

Have you ever wondered how the LG Controller search bar works and takes the LG rig to different places? Let’s understand the process:

Understanding the execute command: In straightforward terms, this method performs a shell command on your master lg terminal.

First things first, What is an SSH session? : A secure, encrypted connection known as an SSH session is created across a network between a client and a server to allow for safe remote access and data exchange. It gives users a safe way to transfer files or use the command-line interface of a remote system.




The Future method is used, which represents a potential result or error that will be available at some point when the user wants.

The SSHSession implies that the method eventually resolves to an SSH connection. The ‘?’ indicates that the type is nullable, meaning the ssh connection might also result in null.

In my case, the execute method takes a String as a parameter. It's a relatively simple function that first checks if the SSH connection is initialised. (I used print statements, but loggers would be much more professional). After checking, it creates a variable execResult of the type SSHSession and tries executing the command in the terminal of your master lg. This command, when executed takes your lg to the specific location.

Credit : Prithvi Dutta