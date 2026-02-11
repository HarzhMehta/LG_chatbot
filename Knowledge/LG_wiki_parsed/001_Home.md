# Home

Home
Documentation
Architecture
Rig Installation
Control Commands
Questions And Answers From The Discord:
Chromium On Liquid Galaxy
Research On Displaying Orbits On Google Earth
Liquid Galaxy Virtual Setup Problems & Solutions
Troubleshooting KML Parsing Issues
Targetting Specific Slave Rigs
Running LG Commands Via SSH
Maintaining An SSH Connection On Flutter Applications
Logging SSH Command Log Outputs
Sending Directional And Rotational Commands To Liquid Galaxy.
Connecting Liquid Galaxy Rigs To Physical Devices Via Port Forwarding.
Using GetX For State Management In Flutter:
Implementing Glass-Morphic And Neu-Morphic UI In Flutter:
Integration Of ML Models In Flutter
Searching For A Place Using The Execute Method
Orbiting Command
NAT Network:
How To Open And Close Chromium Sessions On LG
How To Install Npm Applications On LG
Creating And Representing Large Orbits In The Liquid Galaxy
Liquid Galaxy Virtual Setup Problems & Solutions
Brief On KMLs With Liquid Galaxy
How To Orbit Around A Particular Coordinate?
Host Key Verification Failed Issue Due To Improper Naming Of Slaves While Installing.
How To Pin A Place With A KML Balloon?
Difference Between Lg-Relaunch And Lg-Reboot?
What Is A Widget Tree?
How To Add Beautiful Animations Using Lottie/Hero?
How To Start In The Community?
Introduction To Networks:
Linux Commands Introduction
Questions And Answers From The Discord:
Flying To Different Locations On Google Earth Using Flutter Application.
The Basic LG Tasks Like Reboot LG, Shutdown LG, Relaunch LG And Clean KML Using Flutter Application.
KML (Keyhole Markup Language) And Its Use In The LG Tasks.
Integrating AI Models Into Flutter Applications
Implementing Neumorphism In Flutter
Implementing Glassmorphism In Flutter
How Do Liquid Galaxy Screens Talk To Each Other?
What Is Keyhole Markup Language(KML)?
Common Errors While Setting Up Liquid Galaxy Rig
How To Contribute To LG-Wiki
Kml File Not Display
Error In Install Rig
Server Installation
Docker Installation
Docker Installation
Docker Compose Setup
Test Setup
Migration From Pub.Dev Ssh To Dartssh2 With Version 3.X Of Flutter
Key Points For Installing The LG That Generate The Most Common Errors.
Sending Images About A Real LG Machine.
Liquid Galaxy Non - Google Earth/Chromium Based Apps Setup Guide
Liquid Galaxy App Developer Quick Start Guide
Liquid Galaxy App Developer Quick Start Guide
HOW TO USE THE GOOGLE MAPS API KEY FOR LIQUID GALAXY WITHOUT ANY BILLING ADDRESS
The Credentials/Details Required To Get Connected To LG Rigs, Either Through An LG App Or By Making An App For LG
HOW TO STOP THE EARTH FROM SPINNING CONTINUOUSLY IN THE MASTER VM
Open Sound Control (OSC)
Integration Of Local Database ( Using Hive )
Speech To Text In Flutter
Integration Of Local Database ( Using Hive )
Acknowledgment:
Acknowledgment
Topic 1: SetRefresh For Slaves To Show Logos
Topic 2: Sending And Displaying Logos Or Legends On The Leftmost Slave
Topic 3: Google Maps Integration In The Flutter App
Questions And Answers
Introduction
Unified Modeling Language
WorkLogs
Software Process
Agile Software Development
State Management In Flutter
State Management In Flutter
How To Build A Back-End Using Flask To Integrate Your App With Machine Learning Features?
Tour Of Cities Function In A Liquid Galaxy With Flutter App.
Google Maps Package For Flutter
Retrieve Data Asynchronously In The Form Of Csv In Smart City Dashboard App And Visualise The Data.
Optimizing Navigation And View Control In Liquid Galaxy (LG) (Google Earth):
Creating Basic Presentations With Liquid Galaxy
Creating Basic Presentations With Liquid Galaxy
Uploading KML On Specific Monitors
Generating KML Files Using Flutter Functions:
SetRefresh Function:
Integrating And Managing A CSV-Based Database In Flutter
Enhancing Your Flutter App With Speech Recognition
How To Integrate Bluetooth Functionality Within Your Flutter App
Networking In Flutter: Dio Vs. Http
Bloc Vs. GetX: Flutter State Management
TFlite For AI Model Integration
Connecting To LG Using Device Outside Of Your Host Machine
Using Riverpod’s AsyncValue To Access Loading, Error, Data State On The Connection Screen.
Stop The Earth From Spinning On Startup
Setup Of Liquid Galaxy In A Virtual Machine (VM)
Liquid Galaxy Setup With Flutter App Using SSH And KML
Setup Of Liquid Galaxy In A Virtual Machine (VM)
Liquid Galaxy Content Management System (CMS)
Creating And Initializing A SQFlite Database
Creating And Modifying Tables In A SQFlite Database:
Connection In An API In A Flutter App
Fetching And Displaying API Data Using JavaScript
Why SSH Requests Cannot Be Sent Using Client Side JavaScript And How To Use Python For SSH
Configure Flask Server To Be Accessed From Liquid Galaxy Nodes
Optimizing Android Studio's Emulator For LG Apps
Automated Testing Strategies For Liquid Galaxy Applications
Choosing Between Flutter And The Web Stack For LG Applications
Implementing Free Multi-Language Support In Liquid Galaxy Using Flutter
Generating KML Elements Using Python Scripts For Liquid Galaxy
Integrating Google ARCore With Liquid Galaxy: Creating Mixed Reality Experiences
Converting 3D Blender Model To KMZ File
QR Code Scanner In Flutter
Creating Animated Icons In Flutter Using Rive
Troubleshooting Multi-Node Connectivity In LG Systems
Dynamic KML Overlay Creation
Understanding Celestial Coordinates
How To Use Different Virtual Network Modes To Connect To LG Rig
How To Create Your Own Dockerfile
How To Rebuild Apks From Older Flutter Files
How To Add Voice Commands In LG Web App Voice Page
How To Generate Dynamic Coordinates Using Python In KML
Behind The Working Of Each LG Command
Writing Effective Prompts For API Responses
TroubleShooting Guide: Connecting The Liquid Galaxy Screens With Physical Device/Tab Using Port Forwarding Rules
Creating Constellation Visualizations In LG Sky View Using KML Files
TROUBLESHOOTING GUIDE: VirtualBox Failed To Open Or Create Host Only Ethernet Adapter
Viewing The KML Straight After You Have Uploaded Them
Creating Tab Bar For Liquid Galaxy Apps
Implementing Hero Animations In Flutter App
Adding Semantics In Flutter Apps To Enhance Accessibility
Integrating Google APIs In Flutter Apps
Creating A KML Tour Visualization Screen In Flutter
Integrating Text-To-Speech (TTS) In Flutter Applications
Implementing Zoom In/Out In KML Visualization Using Bloc
MultiSSH Service For Liquid Galaxy
Screenshot Integration For Liquid Galaxy
Robotic Arm Gesture Control For Liquid Galaxy
Questions and Answers from the Discord:

Q1- I can't find Liquid Galaxy controller app on play store ?
A- You can use LVC-located voice CMS which functions in the same way.

Q2- How do I setup virtual machines for Liquid Galaxy?

A- First you will need to download Ubuntu ISO version 16.04 from here. Then you can follow the manual here, along with this short and conscious installation tutorial made by wanna-be contributor Soham Jaiswal here.

Q3- How to start using integrating an application with Liquid Galaxy?

A- You can follow this tutorial by Mentor Vedant Singh as a start here.

Q4- My APK is not connecting to the network even though it was working in debug mode.

A- You need to add user permission to the application in AndroidManifest.xml in the directory android\app\src\main. Add the line: <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>.

Q5- I wrote a KML that should make a picture appear over the map and I am sure the KML file is getting updated but I have to relaunch Liquid Galaxy for it to update.

A6- You have to go to the slave screen: view->sidebar->expand KML sync->right click on Solo KML ->choose properties ->choose refresh ->change time passed Refresh to periodically 1 sec.

Q7- I want to run a KML file on Google Earth?

A- Press Ctrl+O and choose the KML file.

Q-8 The KML file I am is not being sent to Liquid Galaxy even though I was following the tutorial and the function was written correctly.

A- You have to use single quotes when sending the KML file like this example:

Future<SSHSession?> kmlLogo() async {
    final KML = '''
        Kml data
    ''';
    try {
        if (_client == null) {
            print('SSH client is not initialized.');
            return null;
        }
        final resultExct=await _client!.execute("echo '$KML' > /var/www/html/kml/slave_2.kml");
        print("chmod 777 /var/www/html/kml.txt; echo '$KML' > /var/www/html/kml/slave_2.kml");
        return resultExct;
    } catch (e) {
        print('An error occurred while executing the command: $e');
        return null;
    }
}

Q9- What KML file should I update to display an image on it?

A- The files you need will be in var/www/html/kml directory and the file name should be slave_number.kml.

Q10- How can I check the VM IP address that I should use when connecting to it with the app?

A- Type ifconfig in the terminal to view all the connections and IP address of the machine.

Q11- When Google Earth launches the earth keeps rotating indefinitely, how can I stop it?

A- Go to tools-> options -> reduce the fly to speed to 0 -> restore defaults -> ok. You have to do this every time you relaunch the LG.

Q12- I am using a Liquid Galaxy app and it refuses to connect to the VM.

A- Try pinging the VM IP address of the VM from your computer, open terminal and type: ping <ip address>.

Q13- How do I know that Google Earth and Liquid Galaxy have been installed correctly?

A- Google Earth will launch by itself each time you reboot the machine.

Q14- After using a Liquid Galaxy app the app banner keeps appearing on the slave machine?

A- You have to use the Clean logo or Clean KML option from the Liquid Galaxy app settings as it will clean the KML files for the slaves and then relaunch LG.

Q15- 'echo "playtour=Orbit" > /tmp/query.txt' I used this command to enable orbiting but it is not working?

A- You need to first send a KML that has the orbiting functionality, name it orbit and then run the command for it to work.

Q16- Google Earth is not launching by itself when I relaunch the VM?

A- You have to reinstall Liquid Galaxy from the start and be sure to have a stable internet connection. Also make sure that the firewall is disabled by using these commands:

sudo ufw disable
sudo iptables -F

Q17- I was wondering if anyone had this error before that disconnects the client,

A- Implement a reconnectClient function that gets called every 30 seconds while the app is running.

Q18- I get an error message when trying to relaunch stating No route to host. How do I fix it?
A- Check if the username and password for each machine was the same in installation and check that you are using the command when all machines have finished starting up.

Q19- I keep getting this error when I relaunch Liquid Galaxy.
A- Slave machines are not connected with each other. Put them all on the same network. Also check for host-VM network setting. Setup NatNetwork correctly, you can also enable a network dedicated to host only network.

Q20- I keep getting connection timeout between the host and the slaves.

A-

Make sure you connected masters and slave VMs to a NAT network, not NAT, which is used by default.
Make sure your ISP hasn't blocked port 22, try using different network connection like mobile data hotspot.

This Markdown text can be copied and pasted into a GitHub Markdown file.

Credit : Youssef khalid mahmoud