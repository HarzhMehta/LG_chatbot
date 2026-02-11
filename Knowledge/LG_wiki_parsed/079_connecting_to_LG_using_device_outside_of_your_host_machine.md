# connecting to LG using device outside of your host machine

connecting to LG using device outside of your host machine

Problem: Your app is working fine when you’re trying to connect to LG with your host machine’s emulator but fails to connect when you’re testing it on your mobile.

What is port forwarding?
Port forwarding is a method to securely transmit data over an encrypted ssh connection between server and client over a private network. It helps users to connect to client that firewall would prevent otherwise.


Firstly you’ll need to get your Guest VM’s IP address. On linux use Ctr+Alt+T to open the terminal.
Now enter ‘ifconfig’ and note the address at enp0


Now we’ll setup port forwarding
Go to tools > NAT networks > port forwarding
Add your guest VM’s ip address and guest port 22 which is reserved for SSH protocol and leave host IP blank the apply changes


Now if you’re using windows on your host machine, you need to get its ip address using


Copy the IPv4 Address on LAN adapter and enter this address and port 2222 to connect to LG.
If problem still persists try turning off the firewall in your Master VM using
‘sudo ufw disable’

Credit : Shahzeel Ansari