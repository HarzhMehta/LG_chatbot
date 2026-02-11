# How to create your own Dockerfile

How to create your own Dockerfile
How to create your own Dockerfile

STEP 1: Make a file named “Dockerfile” You need to create a base file first, on which it will be automatically identified by Docker as the “Dockerfile”. By Default, the file named “Dockerfile” is automatically taken as a Dockerfile (do not tamper or edit the extension)

STEP 2: Open the file and write the code to set the base image Now type and use the “FROM” keyword to define the starting point for your container.

FROM ubuntu:20.04

You can choose from official images like ubuntu, node, python, alpine, etc.

STEP 3: Now define the working directory Now type and use the “WORKDIR” keyword which defines the container inside the container where commands will run.

WORKDIR /app

NOTE: This sets /app as the working directory inside the container.

STEP 4: Install the necessary dependencies Now type and use the “RUN” keyword to retrieve all the dependencies or software needed by the application in the container

RUN apt-get update && apt-get install -y curl

NOTE: You can install multiple packages by chaining commands.

STEP 5: Copy files into the container Now type and use the “COPY” keyword to copy the files from your local machine into the container.

COPY . /app

This copies all files from the current directory (.) into /app in the container.

STEP 6: Now expose the port Now type and use the keyword “EXPOSE” that defines which ports the container will use for communication.

EXPOSE 80

The above exposes port 80 (typically for web apps)

STEP 7: Set the environmental variables Now set the environmental variables with help of the “ENV”

ENV NODE_ENV=production

The above helps with configuration, like setting the environment to "production".

STEP 8: Define the start command Use “CMD” or “ENTRYPOINT” to specify the command to run where the container starts.

CMD ["python", "app.py"]

NOTE: CMD can be overridden, while ENTRYPOINT is fixed.

STEP 9: Now that your dockerfile is ready, build the image and then run the container with the following commands: BUILD THE IMAGE:

docker build -t my-sample-app .

RUN THE CONTAINER:

docker run -p 80:80 my-sample-app

Example of a sample Dockerfile: (Refer to the directory structure in the first image)

# Use a Python base image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code into the container
COPY . .

# Expose the port that FastAPI will run on
EXPOSE 80

# Set the command to run the FastAPI application with uvicorn
CMD ["uvicorn", "servers:app", "--host", "0.0.0.0", "--port", "80"]
Credit : Tathagat Kumar


How to rebuild apks from older flutter files
How to rebuild apks from older flutter files

Many times, we have an urgent need to compile an apk of a flutter file that we made in the past only to find bugs and errors while rebuilding the apk in the future again. Such errors arise due to several reasons such as deprecated packages, compatibility issues etc. The below documentation will guide on how to tackle the possible errors you will encounter while rebuilding apk of an old flutter app

Verifying your current flutter SDK: Using the right flutter SDK is necessary sometimes in order to adjust to the needs of the flutter file that we are trying to rebuild. For ex: From flutter 3.10.0, dart 3 was introduced.This upgrade to Dart can introduce incompatibilities if the project was written for a version prior to Dart 3. It's important to ensure the Flutter SDK you're using matches the Dart version expected by your project.

You may verify your flutter version by the following command

Flutter --version 

If you wish to switch your flutter version, you may either do it manually with the help of environmental variables or you may use a FVM (Flutter version manager) as follows:

First, install FVM as follows:

dart pub global activate fvm

Now, to install a specific Flutter version, use:

fvm install <version>

To switch to your desired version:

fvm use <version>

Migrate the flutter project: Since our project is built in an older version of Flutter, run “flutter pub get” to fetch the dependencies. In the process, look out for the deprecated or breaking changes in the code which occurs due to
many flutter packages migrating and release a totally new version of that package, abandoning the
old packages and their support completely. In such cases, I recommend mending the code according to the new flutter package that is in support and use. In several cases, I find sticking to older versions of flutter package that have support is better than migrating to newer versions of flutter packages sometimes. Here, just try to update your dependencies in your pubspec.yaml file and experiment out the way that works for you.

Ensure android-specific configuration: One of the most important things you might to keep in mind while rebuilding an apk would be this one.

Update Gradle: Navigate to the android/ directory and open build.gradle. Ensure Gradle wrapper and Android Gradle plugin versions are up-to-date. Set Compile SDK Version: Ensure your android/app/build.gradle specifies a valid compileSdkVersion and targetSdkVersion.

android {
  compileSdkVersion 33
  defaultConfig {
	targetSdkVersion 33
  }
}
Testing the APK: Now after successfully making changes and migrating your old flutter project, it’s time to test it out. It is mostly advisable to run the app in debug mode first and then in release mode, as such a practice helps you to troubleshoot any error you might encounter otherwise.
Credit : Tathagat Kumar


How to Add Voice Commands in LG Web App Voice Page
How to Add Voice Commands in LG Web App Voice Page

This guide explains how to implement voice command functionality in the LG Web App, enhancing the user experience with speech recognition. The implementation involves changes in both the frontend and backend of the application.

Frontend Implementation
Modifying js/components/voice.js
Language Selection for Speech Recognition
The voice recognition system can support multiple languages by listening to the change event on the language selector dropdown.
const languageSelect = this.shadowRoot.getElementById("languageSelect");
languageSelect.addEventListener("change", (event) => {
  switch(event.target.value) {
    case "en":
      recognition.lang = "en";
      break;
    case "hi":
      recognition.lang = "hi";
      break;
    case "es":
      recognition.lang = "es";
      break;
    default:
      recognition.lang = "en";
  }
  console.log("Speech recognition language set to:", recognition.lang);
});
Speech Recognition Configuration
The Web Speech API is used to configure the speech recognition service.
const recognition = new SpeechRecognition();
let isRecognizing = false;
recognition.lang = languageSelect.value;
recognition.interimResults = false;
recognition.maxAlternatives = 1;
recognition.continuous = false;

const updateRecognitionLanguage = () => {
  recognition.lang = languageSelect.value;
  console.log("Speech recognition language updated to:", recognition.lang);
};

languageSelect.addEventListener("change", updateRecognitionLanguage);
updateRecognitionLanguage();
Microphone Button Interaction
Clicking the microphone button starts and stops speech recognition.
micButton.addEventListener("click", () => {
  if (isRecognizing) {
    messageEl.textContent = "";
    isRecognizing = false;
    recognition.stop();
    removeAnimations();
  } else {
    messageEl.textContent = "Start Speaking...";
    recognition.start();
    isRecognizing = true;
    micButton.classList.add("ripple");
    voiceAnimation.classList.add("animate");
  }
});
Speech Recognition Result Handling
recognition.onresult = (event) => {
  const transcript = event.results[0][0].transcript.trim();
  const selectedLanguage = languageSelect.value;
  speech(transcript.toLowerCase(), selectedLanguage);
  isRecognizing = false;
  messageEl.textContent = transcript;
  removeAnimations();
};
Adding New Voice Commands

New voice commands can be added in js/utils/speech.js:

export const speech = async (words, selectedLanguage) => {
  let translatedWords = words;
  const lowerWords = translatedWords.toLowerCase();
  switch (true) {
    case lowerWords.includes("clean") && lowerWords.includes("logos"):
      await cleanlogo();
      break;
    case lowerWords.includes("clean") && lowerWords.includes("balloon"):
      await cleanballoon();
      break;
  }
};
Backend Implementation
Service Layer

Modify the src/services/lgConnectionService.js to define the backend logic for new commands:

export const goToCityService = async (ip, port, username, password, cityName) => {
  const client = new Client();
  try {
    // Add backend logic here
  } catch (error) {
    console.error(error);
  }
};
Controller Layer

In src/controllers/lgConnection.controllers.js, handle API requests:

goToCity = async (req, res) => {
  const { ip, port, username, password, cityName } = req.body;
  try {
    const response = await goToCityService(ip, port, username, password, cityName);
    res.status(200).json(response);
  } catch (error) {
    res.status(500).send("Error processing command");
  }
};
Routing Layer

Add the route in src/routers/lgConnection.router.js:

import { goToCity } from "../controllers/lgConnection.controllers.js";
router.post("/goToCity", goToCity);

By following this guide, developers can easily implement new voice commands into the LG Web App while supporting multiple languages and enhancing user experience with speech recognition.

Credit : Vedang Lokhande