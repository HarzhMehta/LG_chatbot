# Writing Effective Prompts for API Responses

Writing Effective Prompts for API Responses
Introduction

Well-structured prompts help APIs generate accurate JSON responses. A clear prompt ensures correct formatting and meaningful data.

Key Elements of a Good Prompt
Clear Instructions – Define what data is needed.
Expected Output Format – Specify JSON structure.
Detailed Descriptions – Guide content generation.
Consistency – Use fixed attribute names.
Example Prompt

Create an interlinked story about ten different cities. Provide the response in structured JSON format:

{
  "Title": "Story title",
  "Places": [
    {
      "Name": "Place name",
      "Description": "Detailed description",
      "Address": "Full address",
      "City": "City name"
    }
  ]
}

Ensure JSON attribute names match exactly. No Markdown is needed.

A Prompt in Action

Removing various unwanted elements and cleaning the response.

Why This Works
Clear Formatting – Defines structure.
Rich Content – Encourages detailed responses.
Consistency – Ensures correct attributes for easy parsing.
Best Practices
Be specific.
Define JSON output clearly.
Provide length expectations.
Use examples when possible.
Credit : Rohit Kumar


TroubleShooting Guide: Connecting the Liquid galaxy screens with physical Device/Tab using port forwarding rules
Troubleshooting SSH Connection Issues in Liquid Galaxy
There are basically three types of issues that can appear while connecting:
Connection Issues
1. Connection Timed Out

Cause:

The entered IP is incorrect.
No guest machines are running at that IP.
2. Connection Refused

Cause:

The IP is correct, but the port is either blocked or not allowed.
3. kex_exchange_identification: read: connection reset

Cause:

Similar to Connection Refused, but it connects momentarily before disconnecting.
Reasons

After following the official documentation for setting up Liquid Galaxy on a PC and VirtualBox, including configuring port forwarding for connecting with a physical device or tablet, several errors were encountered. Over the course of a week, extensive research was conducted, exploring various articles, Stack Overflow discussions, and mentor recommendations. This process provided valuable insights into:

Port configurations
SSH connections
Network troubleshooting
Primary Causes of Errors:
Incorrect IP configuration
Improperly configured port forwarding

To save others from extensive research, below are effective solutions that address these issues. Implementing these steps will likely resolve connectivity challenges.

Solutions
Keep lg1 (VirtualBox) & PowerShell open on Windows to check for connection status

Use the following command in PowerShell to request a connection:

ssh -p <portNumber> lg@<ipAddress>
portNumber – The port to which the connection is established (e.g., 22).
ipAddress – The IP address of the system (e.g., 192.168.29.239).
Terminology:
In Environment – When connecting within the same environment (e.g., connecting lg1 from Windows PowerShell).
Outside Environment – When connecting screens with a physical device (e.g., phone or tablet).
1. Wrong IP Address Issue
Problem:

While connecting from outside the environment, users often attempt to use the same IP address as the screens, for example:

ssh -p 22 lg@192.168.201.3

This results in a connection timed out error because SSH cannot find 192.168.201.3, as it is an internal IP accessible only by the parent OS (Windows). The correct approach is to use the host IP.

Solution #1: Correct IP Configuration
Step 1: Connect your device to Wi-Fi
Step 2: Configure VirtualBox NAT Network Port Forwarding
Go to VirtualBox Configuration → NAT Network.
Head to Port Forwarding.
Add a new rule:
Host Port: 2222
Guest IP: inet address of lg1.


Important: Do not use the default guest IP (10.0.2.0). To get the correct guest IP:

ifconfig

Copy the inet address and paste it in the Guest IP field.

Step 3: Get Windows IPv4 Address

Open Command Prompt (cmd).
Run:
ipconfig
Identify the IPv4 address of the network you are currently connected to (e.g., Wi-Fi).
Step 4: Test the Connection
Open Windows Terminal.
Run the following command, replacing <Windows_IPv4> with the IP from ipconfig:
ssh -p 2222 lg@<Windows_IPv4>

If the connection is successful, the issue is resolved. If not, proceed to the next solution.

2. Check SSH Server Status
Solution #2: Ensure SSH Server is Running
Open the Linux terminal.
Check if the SSH server is active:
systemctl status ssh
If it is inactive, start it:
sudo systemctl start ssh
Also, verify firewall rules:
sudo ufw allow 22/tcp
sudo ufw enable

If the issue persists, continue to Solution #3.

3. Makeshift Solution (Switch Networks)
Solution #3: Try an Alternative Network Connection

If you've followed Solution #1 and Solution #2 but are still unable to connect, try the following:

Disconnect from Wi-Fi and connect via your phone’s hotspot.
Repeat Solution #1 and check the IP on Windows again.
Try connecting:
ssh -p 2222 lg@192.168.2.56

(Replace 192.168.2.56 with the correct IP shown when using the hotspot.)

Once connected, switch back to Wi-Fi, get the correct IPv4 address (ipconfig), and try reconnecting.
If still facing issues, try switching to a different Wi-Fi network (e.g., a friend's hotspot or a different router).

By following these steps, you should be able to resolve most SSH connection issues when setting up Liquid Galaxy. 🚀

Credit : Rohit Kumar