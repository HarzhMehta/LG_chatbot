# Questions and Answers from the discord:

Questions and Answers from the discord:

Q1- I can't find liquid Galaxy controller app on play store ?
A- you can use LVC-located voice CMS which functions in the same way

Q2- How do I setup virtual machines for liquid galaxy ?
A- first you will need to download ubuntu ISO version 16.04 from here
https://drive.google.com/file/d/1QwMDFWuutEt5Gs1KCvR5XDtkMOMfRqdP/view?usp=share\_link

Then you can follow the manual here:
https://drive.google.com/file/d/1uwWEKms1ZHZoRjn4IKOchk71solLxpuL/view

along with this short and conscious installation tutorial made by wanna-be contributor Soham Jaiswal
https://www.youtube.com/watch?v=CLdUuDHo6lU

Q3- How to start using integrating an application with liquid galaxy ?

A-You can follow this tutorial by Mentor Vedant Singh as a start
https://www.youtube.com/watch?v=Dj26c3-Ha9A&t=4632s

Q4- My apk is not connecting to the network even though it was working in debug mode

A-you need to add user permission to the application in AndroidManifest.xml in the directory android\app\src\main

Add the line : <uses-permission android:name="android.permission.ACCESS\_NETWORK\_STATE"/>

Q5- I wrote a KML that should make a picture appear over the map and I am sure the KML file is getting updated but I have to relaunch liquid galaxy for it to update

Q6- you have to go to the slave screen :
view->sidebar->expand KML sync->right click on Solo KML ->choose properties ->choose refresh ->change time passed Refresh to periodically 1 sec

Q7- I want to run a KMLfile on google earth?
A-Press ctrl+o and choose the KML file

Q- 8 The KMLfile I am is not being sent to liquid galaxy even though I was following the tutorial and the function was written correctly

A-you have to use single quotes when sending the KML file like this example:

 Future<SSHSession?> kmlLogo() async {
    final KML =
    '''
    Kml data 
'''
    ;
    try {
      if (_client == null) {
        print('SSH client is not initialized.');
        return null;
      }
      final resultExct=await _client!.execute("echo '$KML' > /var/www/html/kml/slave_2.kml");
      print(
          "chmod 777 /var/www/html/kml.txt; echo '$KML' > /var/www/html/kml/slave_2.kml"
      );
      return resultExct;
    } catch (e) {
      print('An error occurred while executing the command: $e');
      return null;
    }
  }

Q9- what KML file should I update to display an image on it ?
A-The files you need will be in var/www/html/kml directory and the file name should be slave_number.kml

Q10- How can I check the VM ip address that I should use when connecting to it with the app?
A-Type ifcongif in the terminal to view all the connections and ip address of the machine.

Q11- when google earth launches the earth keeps rotating indefinitely, how can I stop it ?
A- Go to tools-> options -> reduce the fly to speed to 0 -> restore defaults -> ok. You have to do this every time you relaunch the lg

Q12- I am using a liquid galaxy app and it refuses to connect to the VM
A-Try pinging the VM ip address of the VM from your computer ,open terminal and type :

ping  <ip address>

Q13- How do I know that google earth and liquid galaxy have been installed correctly?
A-google earth will launch by itself each time you reboot the machine

Q14- after using a liquid galaxy app the app banner keeps appearing on the slave machine ?

A-you have to use the Clean logo or Clean KML option from the liquid galaxy app settings as it will clean the KML files for the slaves and then relaunch lq

Q15- 'echo "playtour=Orbit" > /tmp/query.txt' I used this command to enable orbiting but it is not working?

A-You need to first send a KMLthat has the orbiting functionality ,name it orbit and then run the command for it to work

Q16- google earth is not launching by itself when I relaunch the VM?

A-You have to reinstall liquid galaxy from the start and be sure to have a stable internet connection also make sure that the fire wall is disabled by using these commands
sudo ufw disable
sudo iptables -F

Q17- I was wondering if anyone had this error before that disconnects the client


A- implement a reconnectClient function that gets called every 30 seconds while the app is running

Q18- I get an error message when trying to relaunch stating No route to host. How do I fix it ?


A-check if the username and password for each machine was the same in installation and check that you are using the command when all machines have finished starting up

Q19- I keep getting this error when I relaunch liquid galaxy


A- Slave machines are not connected with each other. Put them all on the same network. Also check for host-VM network setting.Setup NatNetwork correctly, you can also enable a network dedicated to host only network

Q20- I keep getting connection time out between the host and the slaves


A-Make sure you connected masters and slave vms to a NAT network, not NAT, which is used by default Make sure your ISP hasn't blocked port 22, try using different network connection like mobile data hotspot

Credit : youssef khaled