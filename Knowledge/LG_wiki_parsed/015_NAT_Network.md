# NAT Network:

NAT Network:

When we contributors are to use the LG rig, we most probably are using virtualisation. The master connects to the slaves using the nat network.

Network Address Translation (NAT) is the simplest way of accessing an external network from a virtual machine. Usually, it does not require configuration on the host network and guest system. For this reason, it is the default networking mode in Oracle VM VirtualBox.

A virtual machine with NAT enabled acts like a real computer that connects to the Internet through a router. In this case, the router is the Oracle VM VirtualBox networking engine, which maps traffic from and to the virtual machine transparently. This router is placed between each virtual machine and the host in Oracle VM VirtualBox. This separation maximises security since virtual machines cannot talk to each other by default.

Source:https://www.virtualbox.org/manual/ch06.html

Let's look at the steps to connect your slaves to your master using a Nat Network.

On our virtual machine startup page , we get this Nat Network tab. (mine has been created beforehand, but you can create a new network and add the ipv6 prefix and other details as it is shown with the DHCP server enabled.)


On clicking on the settings of each machine, we navigate to the networks tab and select the nat network that we created; we do the same with all the machines.


Now, what is a DHCP Server? A DHCP Server is a network server that automatically provides and assigns IP addresses, default gateways and other network parameters to client devices. It relies on the standard protocol known as Dynamic Host Configuration Protocol or DHCP to respond to broadcast queries by clients. Source: https://www.infoblox.com/glossary/dhcp-server/


We can very well visualise how a nat Network works with the help of the above diagram.

Credit : Prithvi Dutta


How to open and close Chromium sessions on LG
About