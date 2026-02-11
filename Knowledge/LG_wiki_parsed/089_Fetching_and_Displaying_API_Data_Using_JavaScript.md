# Fetching and Displaying API Data Using JavaScript

Fetching and Displaying API Data Using JavaScript
Fetching Data from APIs

The below image is the content of my JavaScript code file to fetch data from APIs and display that data on my HTML page. In the HTML file, I have two buttons with IDs load-data and clear-data to fetch data and clear data from the HTML file dynamically.

document.addEventListener("DOMContentLoaded", function () {
    document.getElementById("load-data").addEventListener("click", async function () {
      alert("DATA BEING LOADED !!!");
  
      try {
        const response = await fetch("https://jsonplaceholder.typicode.com/posts/1");
        console.log("RAW RESPONSE :- \n")
        console.log(response)
        if (!response.ok) {
          throw new Error('Network response was not ok');
        }
        const data = await response.json();

        document.getElementById("display-data").innerHTML = "Title :- " + data.title + "<br>" + "Data :- " + data.body;
        console.log('FORMATED DATA :-\n', data);
      } catch (error) {
        console.error('Error:', error);
      }
    });

    document.getElementById("clear-data").addEventListener("click", function () {
        alert("DATA BEING CLEARED !!!");
        document.getElementById("display-data").innerHTML = "";
      });

  });

JavaScript Functionality
1. DOMContentLoaded Event
The JavaScript code waits for the DOM to fully load before attaching event listeners to the buttons.
This is also useful if you include the script file in the <head> section instead of at the end of the <body> tag in the HTML file.
2. Fetching Data
When the Load Data button is clicked, an alert is shown, and the fetch API is used to retrieve data from https://jsonplaceholder.typicode.com/posts/1.
The response is checked for errors using response.ok.
The JSON data is parsed using response.json() and displayed in the display-data div.
3. Clearing Data
When the Clear Data button is clicked, the content of the display-data div is cleared.
4. Error Handling
Errors (e.g., network issues, invalid responses) are caught and logged to the console.
Raw Response vs Formatted Response

The below image shows the content of the raw response object received and the formatted response object after using the .json() method.

Raw Response: Allows the user to check the status of the response and other related attributes.
Formatted Response: After using the .json() method, it removes all other information and allows the user to access the main content of the data received as the body of the API response.
Sending Data to APIs
document
    .getElementById("connect-btn")
    .addEventListener("click", async function () {
      const ip = document.getElementById("ip").value;
      const username = document.getElementById("username").value;
      const password = document.getElementById("password").value;
      if (ip && username && password) {
        try {
          // Send a test command to the backend
          const response = await fetch("/check-connection", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ ip, username, password }),
          });

          const result = await response.json();
          if (result.success) {
            document.getElementById("status").textContent = "Master Node Ready";
            document.getElementById("status").style.color = "green";
          } else {
            document.getElementById(
              "status"
            ).textContent = `Error: ${result.error}`;
            document.getElementById("status").style.color = "red";
          }
        } catch (error) {
          document.getElementById("status").textContent = "Connection Failed";
          document.getElementById("status").style.color = "red";
        }
      } else {
        document.getElementById("status").textContent = "Invalid Input";
        document.getElementById("status").style.color = "red";
      }
    });

The above image is of a JavaScript function to send data to a server running on the backend to connect with Liquid Galaxy on a web application.

In this fetch request, along with the API URL, you have to set method = POST to indicate that the request is intended to send data to the specified URL.
The data to be sent is specified in the body of the request, as shown in the code above.
The rest of the handling process is the same as shown in the fetching data process.
Credit : Taha Sadikot


Why SSH Requests Cannot Be Sent Using Client Side JavaScript and How to Use Python for SSH
Introduction

SSH (Secure Shell) is a critical protocol for securely managing and interacting with remote systems. While JavaScript dominates web development, its limitations prevent it from directly sending SSH requests. In this article, we’ll explain why JavaScript cannot handle SSH and how Python offers a powerful alternative for connecting to remote systems and executing commands over SSH.

Why Can't JavaScript Send SSH Requests Directly?

JavaScript, particularly when running in the browser, is designed with strict security constraints that make direct SSH communication impossible. Here’s why:

Sandboxed Environment:
Browsers operate in a highly restricted environment to protect users’ systems. This prevents access to low-level network protocols like SSH.

Lack of Raw TCP/UDP Access:
JavaScript in the browser relies on HTTP/HTTPS protocols. SSH requires raw socket access, which is unavailable in browser-based JavaScript.

Security Concerns:
Allowing direct SSH connections from a browser could expose users to significant risks, such as credential theft and unauthorized server access.

If you need SSH-like functionality in a web application, a backend server or WebSocket proxy is required to bridge the gap.

How to Connect and Execute Commands Over SSH Using Python

Python is a versatile language with libraries like paramiko that allow seamless SSH connections. Here’s how you can connect to a remote server and execute commands.

Connecting to an SSH Server

The paramiko library makes it easy to establish an SSH connection. Below is a basic example:

import paramiko

# Create an SSH client
ssh_client = paramiko.SSHClient()
ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# Connect to the remote server
ssh_client.connect(
    hostname='Master node ip address',
    port=22,
    username='your-username',
    password='your-password'
)

# Execute a command
stdin, stdout, stderr = ssh_client.exec_command("echo 'test' ")

# Read and print the command output
print("Command Output:")
print(stdout.read().decode())

# Close the connection
ssh_client.close()
Credit : Taha Sadikot


Configure Flask Server to Be Accessed from Liquid Galaxy Nodes
The Core Configuration Logic

To ensure the Flask server is accessible to Liquid Galaxy nodes, the following logic is used in your Flask app:

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
Explanation
host='0.0.0.0': This makes the Flask server listen on all available network interfaces, allowing devices on the same network to access it.
port=8000: Specifies the port number on which the Flask server will run. Ensure that this port is open on the machine's firewall.
Steps to Configure the Flask Server
Install Flask

First, ensure Flask is installed on your Python environment:

pip install flask
Create the Flask App

Write the following Flask app code and save it as app.py:

from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/status', methods=['GET'])
def status():
    return jsonify({"message": "Flask server is running and accessible"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
Run the Flask Server

Start the Flask server:

python app.py

The server will now listen on all network interfaces at port 8000.

Find Your Local IP Address

On the machine running the Flask server, find its local IP address. Use the following command:

ip addr show

Note the IP address of the network interface connected to the Liquid Galaxy nodes (e.g., 192.168.1.100).

Curl Command to Access the Flask Server from Nodes

To verify connectivity from a Liquid Galaxy node, use the following curl command:

curl http://192.168.1.100:8000/status

Replace 192.168.1.100 with the actual IP address of the Flask server.

if everything goes well you will see response from flask server on command prompt.

Credit : Taha Sadikot