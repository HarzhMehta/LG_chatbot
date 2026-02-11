# Sending Directional and Rotational Commands to Liquid Galaxy.

Sending Directional and Rotational Commands to Liquid Galaxy.

Using xdotool for Commands\

Normally, you'd press keys to control Liquid Galaxy. But if you're using a mobile device, you need a different way. We use a tool called xdotool to simulate keypresses. Before sending commands, make sure the Google Earth app, which runs on Liquid Galaxy, is open and has connected with the Application via SSH.

Using SSH Libraries
To send commands from a mobile app, we use SSH libraries. For native apps, there's JSch, and for Flutter apps, there's ssh2. These help us connect to Liquid Galaxy's server and send commands remotely.

Directional and Rotational Commands
Below are the different Directional and Rotational commands allowed in Google Earth.

val MOVE_NORTH = “export DISPLAY=:0; xdotool keydown Up;”
val MOVE_SOUTH = “export DISPLAY=:0; xdotool keydown Down;”
val MOVE_WEST = “export DISPLAY=:0; xdotool keydown Left;”
val MOVE_EAST = “export DISPLAY=:0; xdotool keydown Right;”

val ROTATE_LEFT = “export DISPLAY=:0; xdotool keydown ctrl+Left;”
val ROTATE_RIGHT = “export DISPLAY=:0; xdotool keydown ctrl+Right;”


Executing Commands
Below is a simplified function to execute commands using SSH. This function assumes that a connection to the Liquid Galaxy server has already been established. Remember to replace the command with the specific command you want to send, such as moving north or rotating left.

private suspend fun execute(command: String) {
    try {
        if (session != null && connected) {
            val channel = session?.openChannel("exec") as ChannelExec
            channel.setCommand(command)
            channel.connect()
            channel.disconnect()
        }
    } catch (e: Exception) {
        e.printStackTrace()
    }
}
Credit : Sidharth Mudgil


Connecting Liquid Galaxy Rigs to Physical Devices via Port Forwarding.

When running Liquid Galaxy on virtual machines (VMs), connecting physical devices such as smartphones or tablets to the master machine within the VM might be challenging, especially when the master machine's IP address is not directly accessible from the physical network. To resolve this, we can utilize port forwarding.

In computer networking, port forwarding or port mapping is an application of network address translation that redirects a communication request from one address and port number combination to another while the packets are traversing a network gateway, such as a router or firewall.
______________________________________________________________________________________________________________

Steps for Port Forwarding using VirtualBox

Step 1: Identify the IP Address of the Master’s Machine.

Open Terminal.

Write command ifconfig.

Locate and copy the IPv4 address.

Step 2: Write Port Forwarding Rules.

Open VirtualBox Manager.

Go to Tools > Network > NAT Networks.

Click on the NatNetwork and go to Port Forwarding.

Click on the plus icon to create a new rule.

Write a rule for forwarding the SSH port of the master’s machine.

Step 3: Identify the IP Address of the Host Machine.

Open Terminal in your Host Machine.

Write the command ipconfig.

Note down the IPv4 address.

Step 4: Use the IP Address of the Host Machine to connect to Liquid Galaxy. Use the noted IPv4 address from the Host Machine to connect with your mobile devices.

Credit : Sidharth Mudgil