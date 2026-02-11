# Have you faced this error, where your master machine cannot connect with your slave machines. The most common reason that this happens is that you have not configured your network settings properly. More often than not, it is because the network adapter of your VM is not set to “NAT Network”. For this, you have to create a NAT Network inside Virtual Box First and then select the same NAT Network for all of the 3 VMs. The below images demonstrate just that.

Have you faced this error, where your master machine cannot connect with your slave machines. The most common reason that this happens is that you have not configured your network settings properly. More often than not, it is because the network adapter of your VM is not set to “NAT Network”. For this, you have to create a NAT Network inside Virtual Box First and then select the same NAT Network for all of the 3 VMs. The below images demonstrate just that.


Open the Tools Section of Virtual Box and make sure to open the “NAT Networks” tab as shown above. Then click “Create” and that will create a new NAT Network for you. Now you need to edit the settings as shown below. Enable DHCP and set the IPv4 and IPv6 prefixes.


Now, open your Settings of your VM and go to the “Network” Tab and select the NAT Network you just created. In my example, the name of the NAT Network is natnet1. Make sure you have enabled the Network adapter checkbox. Now, repeat this step for all VMs that you have created. After making the above changes, you will definitely be able to use the ping command or the ssh command from you master machine to your slave machines.



Figma Link for the above Design - https://www.figma.com/file/zPPp1iSElYOQs07hY3xo3x/Untitled?type=design&node-id=0%3A1&mode=design&t=Cv83YGZUaYWI9g4p-1

Figma Link for the above Design - https://www.figma.com/file/m6wq79xZHwyEZRtePbgfo3/Liquid-Galaxy-Wiki-2?type=design&node-id=0%3A1&mode=design&t=GCojJKMoYrZ5YIXF-1

Figma Link for the above Design - https://www.figma.com/file/roeJwqNV6ziAPntfNIOyKd/Liquid-Galaxy-Wiki-3?type=design&node-id=0%3A1&mode=design&t=GzhFShTzcWkJrTph-1

Credit : Shaunak Nagrecha