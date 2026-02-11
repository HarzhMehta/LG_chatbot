# Screenshot Integration for Liquid Galaxy

Screenshot Integration for Liquid Galaxy
Screenshot Integration for Liquid Galaxy
Overview

This feature enables capturing a screenshot on an Android device, transferring it to the Master Machine via SSH, and displaying it across Slave Machines in a Liquid Galaxy setup. Ideal for real-time visualizations or multi-screen demos.

Prerequisites
Android Device: Running Flutter (SDK ≥ 3.0).
Flutter Dependencies:
screenshot: ^1.2.3
path_provider: ^2.0.15
dartssh2: ^0.4.0
Liquid Galaxy Setup:
Master Machine (lg1) and Slaves (lg2, lg3, lg4).
SSH enabled on Master with key-based or password auth.
Requirements: Flutter basics, SSH setup, Liquid Galaxy familiarity.
Step 1: Capture Screenshot

Capture the app’s UI using the screenshot package.

Setup Dependencies

In pubspec.yaml:

dependencies:
  screenshot: ^1.2.3
  path_provider: ^2.0.15
  dartssh2: ^0.4.0

Run flutter pub get.

Implementation

In home_screen.dart:

import 'package:flutter/material.dart';
import 'package:screenshot/screenshot.dart';
import 'dart:io';
import 'package:path_provider/path_provider.dart';

class HomeScreen extends StatelessWidget {
  final ScreenshotController screenshotController = ScreenshotController();

  Future<void> captureAndSaveScreenshot() async {
    try {
      final directory = await getApplicationDocumentsDirectory();
      final imagePath = '${directory.path}/screenshot.png';
      await screenshotController.captureAndSave(
        directory.path,
        fileName: 'screenshot.png',
        pixelRatio: 1.0, // Adjust for quality
      );
      print('Screenshot saved: $imagePath');
      await sendScreenshotToMaster(imagePath);
    } catch (e) {
      print('Capture error: $e');
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Screenshot(
        controller: screenshotController,
        child: Column(
          children: [
            Expanded(child: Container(color: Colors.blue)), // Sample UI
            ElevatedButton(
              onPressed: captureAndSaveScreenshot,
              child: Text('Capture & Send'),
            ),
          ],
        ),
      ),
    );
  }
}
Step 2: Send to Master Machine

Transfer the screenshot to the Master using SSH/SFTP.

SSH Setup

In multi_ssh_service.dart:

import 'package:dartssh2/dartssh2.dart';
import 'dart:io';

class MultiSSHService {
  late SSHClient _activeClient;

  Future<void> connect(String host, String user, String pass) async {
    _activeClient = SSHClient(
      await SSHSocket.connect(host, 22),
      username: user,
      onPasswordRequest: () => pass,
    );
    print('Connected to $host');
  }

  Future<void> sendScreenshotToMaster(String filePath) async {
    try {
      final sftp = await _activeClient.sftp();
      const remotePath = '/home/master/screenshots/screenshot.png';
      final file = File(filePath);
      final remoteFile = await sftp.open(
        remotePath,
        mode: SftpFileOpenMode.create | SftpFileOpenMode.write,
      );
      await remoteFile.write(file.openRead().cast());
      print('Uploaded to $remotePath');
      await distributeScreenshot(remotePath);
    } catch (e) {
      print('Upload error: $e');
    }
  }
}
Step 3: Distribute to Slaves

Copy the screenshot to Slaves via SCP.

Implementation

In multi_ssh_service.dart:

Future<void> distributeScreenshot(String masterFilePath) async {
  try {
    final slaves = ['lg2', 'lg3', 'lg4'];
    for (var slave in slaves) {
      final slavePath = '/home/$slave/screenshots/screenshot.png';
      final scpCommand = 'scp $masterFilePath $slave:$slavePath';
      final result = await _activeClient.run(scpCommand);
      print('Sent to $slave: ${String.fromCharCodes(result)}');
    }
  } catch (e) {
    print('Distribution error: $e');
  }
}
Step 4: Display on Liquid Galaxy

Generate a KML file to show the screenshot across all screens.

Implementation

In multi_ssh_service.dart:

Future<void> displayScreenshot() async {
  const kmlContent = '''
  <kml xmlns="http://www.opengis.net/kml/2.2">
    <Document>
      <name>Screenshot Overlay</name>
      <GroundOverlay>
        <Icon><href>http://lg1:81/screenshots/screenshot.png</href></Icon>
        <LatLonBox>
          <north>90</north><south>-90</south><east>180</east><west>-180</west>
        </LatLonBox>
      </GroundOverlay>
    </Document>
  </kml>
  ''';
  
  final tempDir = await getTemporaryDirectory();
  final kmlFile = File('${tempDir.path}/screenshot.kml');
  await kmlFile.writeAsString(kmlContent);
  
  // Upload to Master
  final sftp = await _activeClient.sftp();
  await sftp.open('/home/master/screenshot.kml', mode: SftpFileOpenMode.create | SftpFileOpenMode.write)
    .then((remote) => remote.write(kmlFile.openRead().cast()));
  
  // Run KML
  await _activeClient.run('earth --kml=/home/master/screenshot.kml');
  print('Screenshot displayed');
}
Configuration Tips
Android Permissions: Add <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE"/> in AndroidManifest.xml (for Android < 10).
SSH Keys: Set up ~/.ssh/authorized_keys on Slaves for passwordless SCP.
Web Server: Run python -m http.server 81 on Master in /home/master/screenshots/ to serve images.
Troubleshooting
Screenshot Fails: Check storage permissions or pixelRatio value.
SSH Errors: Verify IP, port 22 access, and credentials.
Image Not Showing: Confirm web server is running and KML path is correct.
Slaves Out of Sync: Ensure all machines are on the same network.
Enhancements
Auto-Capture: Use Timer.periodic(Duration(seconds: 5), (_) => captureAndSaveScreenshot());.
Compression: Add image package to resize/compress screenshots.
UI Feedback: Show a loading spinner during transfer.
Credit : Om Sharma


Robotic Arm Gesture Control for Liquid Galaxy
Robotic Arm Gesture Control for Liquid Galaxy
Overview

This project integrates a gesture-controlled robotic arm with the Liquid Galaxy system to enable touchless, intuitive control of virtual globes and visual content. Through predefined hand gestures, users can zoom, pan, and fly to locations on Google Earth running on Liquid Galaxy.

This interface enhances accessibility, engagement, and user interaction — ideal for educational environments, museums, smart classrooms, and public demos.

Objective

To enable real-time interaction with the Liquid Galaxy system using physical gestures detected by a robotic arm equipped with motion sensors or vision-based tracking.

System Components

Robotic Arm
A physical robotic arm capable of mimicking hand movements or detecting gestures.
Optional: 3D-printed or commercial robotic kits like uArm, OWI, or DIY ESP32/Arduino arms.

Sensors
For detecting gestures via:

IMU Modules: e.g., MPU6050, MPU9250 (Accelerometer + Gyroscope)
Camera Modules: For AI-based gesture recognition (e.g., OpenCV or MediaPipe-based detection)

Microcontroller / Embedded Device

Platform replaced with Flutter App running on mobile or embedded systems.
Purpose: Reads sensor data or camera feed, classifies gestures, and sends the result to the host via serial/network.

Communication Bridge (Python Script)

Interprets gestures
Translates to valid Liquid Galaxy commands
Sends these commands via SSH to the Master machine

Liquid Galaxy Setup
Must be pre-configured with:

SSH access
query.txt injection script enabled
Google Earth running in Liquid Galaxy mode
System Architecture
graph TD
A[User's Hand Gesture] --> B[Flutter Gesture Detector]
B --> C[Gesture Data]
C --> D[Host Python Script]
D --> E[SSH to LG Master Node]
E --> F[Google Earth Executes Action]
Gesture-to-Command Mapping
Gesture Detected	Interpreted Action	LG Command Description
Hand Up	Zoom In	zoom=1
Hand Down	Zoom Out	zoom=-1
Palm Open	Fly to Location	<LookAt>...</LookAt>
Fist	Pause	pause=1
Hand Rotate Clockwise	Pan Right	pan=1
Hand Rotate Counterclockwise	Pan Left	pan=-1

You can customize gestures in the Flutter app or Python bridge script.

Flutter App (Dart)

A companion Flutter app to:

Detect gestures
Send gesture data to host machine over serial or socket
Display live gesture data
Provide manual control options (optional)
Example Flutter Gesture Sending (via HTTP or Socket)
import 'dart:convert';
import 'package:http/http.dart' as http;

Future<void> sendGesture(String gesture) async {
  final response = await http.post(
    Uri.parse('http://<host_ip>:5000/gesture'),
    headers: {'Content-Type': 'application/json'},
    body: jsonEncode({'gesture': gesture}),
  );

  if (response.statusCode == 200) {
    print('Gesture sent: $gesture');
  } else {
    print('Failed to send gesture');
  }
}

Replace <host_ip> with the IP of the system running the Python bridge.

Python Host Script

Install requirements:

pip install flask paramiko
Python Gesture Bridge
from flask import Flask, request, jsonify
import paramiko

app = Flask(__name__)

gesture_to_command = {
    "UP": "zoom=1",
    "DOWN": "zoom=-1",
    "PALM": "flytoview=<LookAt><longitude>-122</longitude><latitude>37</latitude><altitude>0</altitude><range>15000</range><tilt>0</tilt><heading>0</heading><altitudeMode>relativeToGround</altitudeMode></LookAt>",
    "FIST": "pause=1",
    "CLOCKWISE": "pan=1",
    "COUNTER": "pan=-1"
}

def send_lg_command(command):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect('lg1', username='lg', password='lg')  # Update with actual credentials
    ssh.exec_command(f"echo '{command}' > /tmp/query.txt")
    ssh.close()

@app.route('/gesture', methods=['POST'])
def handle_gesture():
    data = request.json
    gesture = data.get('gesture')
    if gesture in gesture_to_command:
        send_lg_command(gesture_to_command[gesture])
        return jsonify({'status': 'success', 'command': gesture_to_command[gesture]})
    return jsonify({'status': 'error', 'message': 'Unknown gesture'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
Installation & Setup
Hardware

If using MPU6050 (IMU) with external microcontroller:

Connect VCC → 5V, GND → GND, SDA → A4, SCL → A5
Use serial to send data to Python host (or route through Flutter via Bluetooth/USB)

If using camera-based gesture tracking (preferred for Dart):

Use MediaPipe or custom ML model in Flutter
Software
Run Python Flask bridge on host
Run Flutter app and perform gestures
Ensure SSH is configured on LG master
Enable /tmp/query.txt injection for LG commands
Testing Procedure
Start Python bridge script:
python3 lg_gesture_bridge.py
Run Flutter app and perform gestures
Observe:
Flutter UI logs
Python server terminal output
Liquid Galaxy response (zoom, pan, fly, etc.)
Real-World Use Cases
Smart Classrooms: Teachers control maps hands-free
Accessible Tours: Gesture-based navigation for differently abled users
Exhibitions & Booths: Futuristic, touchless control attracts visitors
Conclusion

This project proves that gesture-based robotic controls can provide a futuristic and accessible way to interact with immersive systems like Liquid Galaxy. It combines computer vision, sensors, and remote command execution in a meaningful and creative way, ideal for innovation-focused applications and educational demos.

Credit : Om Sharma