# Open Sound Control (OSC)

Open Sound Control (OSC)


What is OSC ?

→ OSC (Open Sound Control) is a protocol for digital music/multimedia devices developed at UC Berkeley at their Center for New Music and Audio Technology (CNMAT).
→ Like MIDI, OSC is designed for real-time control of sound/media.




Advantages of OSC

OSC is Open : OSC’s address space is entirely user-defined, thereby allowing it to be both lightweight and endlessly customizable and extensible to the user’s specific needs. OSC messages are differentiated from one another by a URI-style symbolic naming scheme allowing for hierarchical organization of the address space. In fact, the whole of this paragraph corresponds to a valid OSC message.

OSC is Accurate : Open Sound Control messages support a wide variety of symbolic and high-resolution data types. OSC messages can embed high-resolution time tags for accurate temporal coordination and can be assembled into ‘bundles’ to ensure simultaneous delivery and execution.

OSC is Flexible : Open Sound Control includes a pattern matching language to specify multiple recipients of a single message. It is designed for maximum interoperability and thus provides a ready solution for communicating between applications and devices, both locally and over a network.




To Use OSC in Flutter
We use the osc package in order to implement OSC functionality in Flutter Application.

Currently OSC is being used in LG Laser Slides Application which allows users to manipulate the laser slides in the BEYOND software from a tablet device.

Adding required dependency:

dependencies:
  osc: ^1.0.0


First We have to create a client to connect with Server

OSCSocket needs two parameters i.e Destination Ip address, and Destination Port Number In order to initialize the client.

 final client = OSCSocket(destination: ipaddress,destinationPort: port);


Then to send messages to the server we use following method

  // send commands to server
  void sendMessage(){
    final message = OSCMessage(ipaddress,
      arguments: [
           //List of objects(List<Object>) that need to be transmitted.
              ]);
    try {
      client.send(message);
      return true;
    } catch (e) {      
      return false;
    }
  }
Credit : Vivek Maurya


Integration of Local Database ( Using Hive )


While writing an app that needs to persist and query large amounts of data on the local device,we consider using a database instead of a local file or key-value store. In general, databases provide faster inserts, updates, and queries compared to other local persistence solutions.

No SQL Database - NoSQL databases (aka "not only SQL") are non-tabular databases and store data differently than relational tables. NoSQL databases come in a variety of types based on their data model. The main types are document, key-value, wide-column, and graph. They provide flexible schemas and scale easily with large amounts of data and high user loads.

We can use Hive, which is a lightweight and fast NoSQL database that can be used to store data in Flutter applications.




Using Hive Database :

Initializing Hive
Initializing Hive with a valid directory in app files or we can also provide a subdirectory:

await Hive.initFlutter();


Opening a Box
All of the data is stored in boxes.\

var box = await Hive.openBox('testBox');


Read & Write
Hive supports all primitive types, List, Map, DateTime, BigInt and Uint8List.

import 'package:hive/hive.dart';

void main() async {
  //Hive.init('somePath') -> not needed in browser

  var box = await Hive.openBox('testBox');

  box.put('name', 'David');
  
  print('Name: ${box.get('name')}');
}
Credit : Vivek Maurya


Speech To Text in Flutter

Speech-to-text functionality in Flutter can be implemented using various plugins that leverage the underlying native capabilities of the device.

By using this functionality we can convert short phrases or voice commands to text form.

Flutter, being a versatile UI toolkit, allows developers to integrate speech-to-text features seamlessly into their applications.




How to implement speech-to-text functionality in Flutter:

Adding required dependencies:

dependencies:
  speech_to_text: ^6.6.1


Add the required permission to <project root>/android/app/src/main/AndroidManifest.xml for android :

<uses-permission android:name="android.permission.RECORD_AUDIO" />
<uses-permission android:name="android.permission.INTERNET"/>
<queries>
    <intent>
        <action android:name="android.speech.RecognitionService" />
    </intent>
</queries>


Start Listening :

final SpeechToText _speechToText = SpeechToText();
bool _speechEnabled = false;
String _lastWords = "";

final TextEditingController _textController = TextEditingController();


Added a SpeechToText object, a boolean variable to check if SpeechToText is listening or not, a String variable to get the converted text and a TextEditingController for the TextField which will show the converted text in it.

Write init, start, stop and result functions

void _initSpeech() async {
    _speechEnabled = await _speechToText.initialize();
  }

  /// Each time to start a speech recognition session
  void _startListening() async {
    await _speechToText.listen(
      onResult: _onSpeechResult,
      listenFor: const Duration(seconds: 30),
      localeId: "en_En",
      cancelOnError: false,
      partialResults: false,
      listenMode: ListenMode.confirmation,
    );
    setState(() {});
  }

  /// Manually stop the active speech recognition session
  /// Note that there are also timeouts that each platform enforces
  /// and the SpeechToText plugin supports setting timeouts on the
  /// listen method.
  void _stopListening() async {
    await _speechToText.stop();
    setState(() {});
  }

  /// This is the callback that the SpeechToText plugin calls when
  /// the platform returns recognized words.
  void _onSpeechResult(SpeechRecognitionResult result) {
    setState(() {
      _lastWords = "$_lastWords${result.recognizedWords} ";
      _textController.text = _lastWords;
    });
  }


→ _initSpeech() : to initialise
→ _speechToText which will return a boolean value. If it starts listening without any error it will return true so _speechEnabled will be true.

→ _startListening() : to start listening. In this function we will call _onSpeechResult function and we can determine listening duration, language and if we want to get the converted text partially or after finishing speech we have to set it to false.

→ _stopListening() : to stop listening.
In this function we have used _speechToText.stop() that will immediately stop the listening service if called upon.

→ _onSpeechResult() : to get the converted text. In this function we will append the new converted text to the texts that were converted before so we won’t lose these texts when we want to speak more than one time.

Calling these functions :

In initState we will check if it started listening or not. If not we will call _initSpeech() function to initialize _speechToText() object.

 @override
  void initState() {
    super.initState();
    if (!_speechEnabled) {
      _initSpeech();
    }
  }


And on clicking on the microphone button in UI (which we can add with on pressed set on _startListening), _startListening() will be called and We can start speaking.\

Credit : Vivek Maurya