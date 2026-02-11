# Migration from pub.dev ssh to dartssh2 with version 3.x of flutter

Migration from pub.dev ssh to dartssh2 with version 3.x of flutter

Introduction

Each entry has to have the clearest definition of what the entry is, and what part of the Liquid Galaxy handles, it can be UX side (functions on the apps in Flutter or JAVA) or the rig side (all the things related to the Liquid Galaxy cluster and his network, including the AI server and the Dockers we use).
Please write with clarity for others to understand, and quote code in the right way. Add graphics if needed, and remember to store the images in the same folder independently.
TIP: it's better that you send us a previous email with what 3 contents you want to create for the wiki, as many other contributors may have chosen the same.
Each entry has to be a minimum of half a page, as you have to explain the aforementioned parts and the code or instructions involved.
You’ll be credited if the entry is published, and also you can be invited to write other ones if the ones you choose have been already written many times.
Send proof of this task to liquidgalaxylab@gmail.com with the link of the shared Google Drive folder, with open-to-anybody link permissions as mentors will need access to it. Have this folder ready for all the processes.
Please name the doc with your name and GSoC2024. We’ll not accept pdfs or .docx Drop too a DM to admins in our Discord saying the doc is ready.

→ Migration from pub.dev ssh to dartssh2 with version 3.x of flutter
→ key points for installing the LG that generate the most common errors.
→ Sending images about a real LG machine.

Hello community!
I'm reaching out today to discuss a topic that gave me major headaches during my recent migration from Flutter 3: Migration from pub.dev ssh to dartssh2 with version 3.x of flutter. This particular aspect caused quite a stir, and I'm hoping to help others avoid similar struggles.

Comparison of dartssh vs. dartssh2

dartssh and dartssh2 are two Flutter packages that allow interaction with SSH and SFTP servers. However, there are some key differences between them:
dartssh:
→ Implementation: Uses platform-native libraries (NMSSH for iOS and JSch for Android).
→ Maintenance: No longer actively maintained for 3 years and has known issues.
→ Compatibility: Not compatible with Dart 3.
→ License: MIT

dartssh2:
→ Implementation: Written entirely in Dart, making it more portable and free of native platform dependencies.
→ Maintenance: Actively maintained and frequently updated.
→ Compatibility: Compatible with Dart 3.
→ License: MIT

Migrating from dartssh to dartssh2

If you are currently using dartssh in your Flutter project, it is recommended to migrate to dartssh2 to take advantage of its benefits and avoid compatibility and maintenance issues.
Here are some general steps for the migration:

→ Replace the dependency: In your pubspec.yaml file, replace the ssh dependency with dartssh2.

→ Update imports: Update imports from package:ssh/ssh.dart to package:dartssh2/dartssh2.dart in your code files.

→ Code adjustments: Keep in mind that the dartssh2 API differs slightly from dartssh. You may need to review the dartssh2 documentation and make minor adjustments to your code to adapt it to the new API.

For a more detailed guide on migration and API differences, it is recommended to consult the documentation of both packages:

→ ssh: https://pub.dev/packages/ssh
→ dartssh2: https://pub.dev/packages/dartssh2

Keep in mind that this is a general guide and you may need to adapt the process to your specific project. If you encounter difficulties during the migration, you can consult the Flutter community resources or seek help from an experienced developer.

→ https://github.com/TerminalStudio/dartssh2
→ https://github.com/shaqian/flutter_ssh

Credit : Gerard Monsó


Key points for installing the LG that generate the most common errors.


Introduction

Each entry has to have the clearest definition of what the entry is, and what part of the Liquid Galaxy handles, it can be UX side (functions on the apps in Flutter or JAVA) or the rig side (all the things related to the Liquid Galaxy cluster and his network, including the AI server and the Dockers we use).
Please write with clarity for others to understand, and quote code in the right way. Add graphics if needed, and remember to store the images in the same folder independently.
TIP: it's better that you send us a previous email with what 3 contents you want to create for the wiki, as many other contributors may have chosen the same.
Each entry has to be a minimum of half a page, as you have to explain the aforementioned parts and the code or instructions involved.
You’ll be credited if the entry is published, and also you can be invited to write other ones if the ones you choose have been already written many times.
Send proof of this task to liquidgalaxylab@gmail.com with the link of the shared Google Drive folder, with open-to-anybody link permissions as mentors will need access to it. Have this folder ready for all the processes.
Please name the doc with your name and GSoC2024. We’ll not accept pdfs or .docx Drop too a DM to admins in our Discord saying the doc is ready.

→ Migration from pub.dev ssh to dartssh2 with version 3.x of flutter
→ key points for installing the LG that generate the most common errors.
→ Sending images about a real LG machine.




Liquid Galaxy Installation: Key Points to Avoid Common Errors

This guide highlights several crucial aspects of Liquid Galaxy installation that often lead to errors if not addressed correctly. By following these key points, you can significantly increase your chances of a smooth and successful installation.




1. Unique Network Identifier (Octet):

During installation, you will be prompted to choose a unique octet (number between 1 and 254). This identifier distinguishes your Liquid Galaxy setup from others on the same network, preventing conflicts.




2. Machine ID and Ubuntu Username:

Ensure you have readily available:
The numeric portion of your LGX machine name (e.g., for lgX1, the ID is 1). Your Ubuntu username.




3.Reinstallation for Persisting Errors:
If you encounter any unresolved errors after completing the installation process, it's recommended to reinstall on all machines. This helps ensure a clean and consistent setup across your Liquid Galaxy network.




4. Installation Order:
The master screen must be the first device installed. Subsequent installations should follow in the order of their intended use (slave screens, etc.).




5.Network Connectivity:
Prior to installation, verify all participating Ubuntu devices are connected to the same network with active internet access. This ensures proper communication and resource retrieval during the installation process.

By adhering to these key points, you can minimize potential pitfalls and streamline your Liquid Galaxy installation journey. Remember, if you encounter any difficulties, don't hesitate to consult the Liquid Galaxy community or seek assistance from experienced developers.\

Credit : Gerard Monsó


Sending images about a real LG machine.


Introduction

Each entry has to have the clearest definition of what the entry is, and what part of the Liquid Galaxy handles, it can be UX side (functions on the apps in Flutter or JAVA) or the rig side (all the things related to the Liquid Galaxy cluster and his network, including the AI server and the Dockers we use).
Please write with clarity for others to understand, and quote code in the right way. Add graphics if needed, and remember to store the images in the same folder independently.
TIP: it's better that you send us a previous email with what 3 contents you want to create for the wiki, as many other contributors may have chosen the same.
Each entry has to be a minimum of half a page, as you have to explain the aforementioned parts and the code or instructions involved.
You’ll be credited if the entry is published, and also you can be invited to write other ones if the ones you choose have been already written many times.
Send proof of this task to liquidgalaxylab@gmail.com with the link of the shared Google Drive folder, with open-to-anybody link permissions as mentors will need access to it. Have this folder ready for all the processes.
Please name the doc with your name and GSoC2024. We’ll not accept pdfs or .docx Drop too a DM to admins in our Discord saying the doc is ready.

→ Migration from pub.dev ssh to dartssh2 with version 3.x of flutter
→ key points for installing the LG that generate the most common errors.
→ Sending images about a real LG machine.




Snippet 1: Sending Data to Liquid Galaxy

_lgService.sendKml(
   satelliteData.toPlacemarkEntity(),
   images: [
 {
   'name': 'fire.png',
   'path': 'assets/images/fire.png',
 }
]
);


1 - This snippet uses a service called _lgService to send data in KML format. KML is a language for expressing geographic information and annotations, commonly used in visualization tools.
2 - The data that is sent includes two parts:

2.1 - Placemark Entity: Created from satelliteData using toPlacemarkEntity(). Represents a specific location or point of interest on the map.

2.2 - Images: The code provides a list of images with their names ('name') and paths ('path') within the app's assets.




Snippet 2: Uploading Images to Server

for (var img in images) {
 final image = await _fileService.createImage(img['name']!, img['path']!);
 await _sshService.upload(image, img['name']!);
}


1 - This snippet iterates through the list of images from the previous snippet.
2 - For each image:
2.1 - It calls _fileService.createImage() to create a local copy of the image in the application's documents directory. This helps with potential network limitations or caching needs.
2.2 - The _sshService.upload() method then uploads the local image file to the server using SFTP (Secure File Transfer Protocol). The specific filename on the server is provided.




Snippet 3: Creating Local Image Copy

Future<File> createImage(String name, String imagePath) async {
 final directory = await getApplicationDocumentsDirectory();
 final file = File('${directory.path}/$name');
 final imageData = await rootBundle.load(imagePath);
 final bytes = imageData.buffer
     .asUint8List(imageData.offsetInBytes, imageData.lengthInBytes);
 file.writeAsBytesSync(bytes);
 return file;
}


1 This function, createImage, takes the image name and path within the application's assets as input.
2 It retrieves the application's documents directory and creates a file path for the local copy of the image.
3 It then loads the image data from the provided path using rootBundle.load().
4 The code extracts the raw byte data from the loaded image.
5 Finally, it writes the byte data to the newly created local file.




Snippet 4: Uploading File to Server

/// Connects to the current client through SFTP, uploads a file into it and then disconnects.
upload(File inputFile, String filename) async {
 Future.delayed(const Duration(seconds: 3));
 try {
   bool uploading = true;
   final sftp = await _client?.sftp();
   final file = await sftp?.open('/var/www/html/$filename',
       mode: SftpFileOpenMode.truncate |
           SftpFileOpenMode.create |
           SftpFileOpenMode.write);
   var fileSize = await inputFile.length();
   file?.write(inputFile.openRead().cast(), onProgress: (progress) {
     if(fileSize == progress){
       uploading = false;
     }
   });
   if(file==null){
      print('null');
      return;
   }
   await waitWhile(() => uploading);
 } catch (error) {
   if (kDebugMode) {
     print(error);
   }
 }
}


1 - This function, upload, handles uploading a file to the server via SFTP.
2 - Try to establish an SFTP connection and open a file on the server with write permissions.
3 - Retrieves the size of the local file.
4 - It reads the contents of the local file in chunks and writes it to the open file on the server. It also includes a progress tracking mechanism.
5 - Error handling is included:
5.1 - If the server file cannot be opened, log a message.
5.2 - If any other error occurs during loading, log the error if debug mode is enabled.




Overall, these snippets work together to:

→ Prepare data for visualization (KML including placemark and images).
→ Create local copies of images on the device if needed.
→ Upload the images to a server using SFTP.

This facilitates displaying the images and associated information on a Liquid Galaxy system for interactive visualization.

→ https://pub.dev/packages/path_provider
→ https://github.com/TerminalStudio/dartssh2

Credit : Gerard Monsó


Liquid Galaxy Non - Google Earth/Chromium Based Apps Setup Guide


Aim of this guide

Liquid Galaxy is a suite of apps providing an immersive experience beyond just google earth based apps. Some of the highlights include the space chess apps and LG retro gaming apps. To use a Liquid Galaxy cluster with apps like these, you are just using chromium apps on the rig itself, however the controller part remains pretty much the same on android. The motivation of this guide is to bridge the gap between the resources available on the google earth based and chromium based side of Liquid Galaxy App setup procedures. This guide will help serve as a one stop shop for helping you setup both and hopefully give an idea on how to set up apps like these. Most of the contributors of the Liquid Galaxy Project have been Flutter developers since 2022 and are not well versed in the Node.js side of things, so this guide should prove especially useful to them.

Structure of this guide

This guide will walk you through the setup of Node.js and surrounding dependencies that are required by most Liquid Galaxy chromium based projects, and also hopefully help you gain some insight on how the browser instances of chromium based liquid galaxy apps sync their screens with each other in real time. Space Chess and Liquid Galaxy Retro Gaming are the 2 apps that have apps available on the LiquidGalaxyLAB play store storefront as of writing of this guide and we would therefore be focusing on these 2 especially.




Common Guide

The initial setup of all chromium based apps on liquid galaxy is same. As all applications are required to be self hosted, we require a runtime to serve our app on the rigs, and all chromium apps are on js, thus NodeJS has been chosen as the runtime of choice for chromium based Liquid Galaxy applications. This can be done by hosting a server on the master and opening a chromium instance on it and the slaves who then access the page that is served on the master.

Liquid Galaxy chromium apps are typically built on Node.js commonly and so are Space Chess and all of the mini games present in Liquid Galaxy Retro Gaming, thus to start out we must install Node.JS. Unlike most other utilities, Node.JS does not install with the base Liquid Galaxy install or come with the Ubuntu install. Thus we must install it ourselves.

Installing NodeJS

NodeJS installation can present some dilemmas to someone new to it as there are many methodologies one can install on an Ubuntu system.

Getting it from apt is NOT recommended so
❌sudo apt install nodejs❌
This is because the apt version of node js present on ubuntu 16 is version 4 by default which is ancient compared to even the best chromium apps for Liquid Galaxy.

Most chromium apps on Liquid Galaxy specify a requirement of NodeJS v14-16 to run. It is thus recommended to install the runtime using NVM or Node Version Manager. It is linked below.
https://github.com/nvm-sh/nvm
After installation of NVM you can follow the guide present on NVM’s github to install a specific version of node, it needs to be with v14 and v16 for compatibility with SpaceChess and LG Retro Gaming.

Once installed, you can check if it has installed correctly, you may enter “node -v” in a terminal and observe output. If the resulting text is the version number of the NodeJS version you installed, everything is fine and you may proceed, otherwise you need to repeat prior steps and lookout for any errors and fix them before proceeding further.

Installing Required Node Modules

All Liquid Galaxy Chromium Apps to date have run on PM2 (Process Manager 2). It is a node package which enables the dev to keep the app online forever and from crashing, it also has an internal load balancer to help ease out load conditions. You can install pm2 by the following command,
“Sudo npm i -g pm2”
Note for non linux/web dev folk:
Sudo means that we require elevated/admin privileges
Npm is the node package manager
I is short for install
-g is the global flag which makes it so that the package will be installed globally at the system scope Pm2 is the package name that we are installing




Installing the Apps

Firstly it needs to be made sure that the Liquid Galaxy Core is installed correctly as all chromium apps depend on the initial configs it generates.
Installing on Server
The apps only need to be installed on the Master node of the cluster. To do this, you can clone the repository that you need…
Pacman: https://github.com/LiquidGalaxyLAB/galaxy-pacman
Asteroids: https://github.com/LiquidGalaxyLAB/galaxy-asteroids
Snake: https://github.com/LiquidGalaxyLAB/galaxy-snake
Pong: https://github.com/LiquidGalaxyLAB/galaxy-pong
Space Chess: https://github.com/PabloSanchi/SpaceChessScreens

Once cloned, you can cd into the relevant directory and run the install script using “./install.sh” and once that is done you can reboot as a practice to proceed further.




Running the apps:

The apps can be run by simple changing directory into the app’s directory and running open.sh script there.

Specifically for space chess, you must run this command “ssh -o TCPKeepAlive=yes -R 80:localhost:8120 nokey@localhost.run”

And enter yes to connect.

Similarly you can close them by running the close script present in the same folder.




App Guides

To get setup with the specific apps present on the Tablet side of things you can download their relevant apps and check the contents of readme as it mentions what ports would be connectable for the matter of the game to be interactable to the controller app. This port varies project to project and thus reading directly would be best.




Conclusion
In this guide we have learnt how easy and lean it is to set up chromium based liquid galaxy apps. I hope this guide helped you, especially those not on the js/web dev side.

Credit : Soham Jaiswal