# Implementing Hero Animations in Flutter App

Implementing Hero Animations in Flutter App
Implementing Hero Animations in Flutter Apps

Flying an image from one screen to another is called a hero animation in Flutter, though the same motion is sometimes referred to as a shared element transition.

Step 1: Identify the Shared Element

Determine the widget you want to share between the source and destination page. It could be an icon, image, or any visually prominent element.

Step 2: Wrap the Element in the Hero Widget

To enable Hero animations, wrap the shared element in the Hero widget on both the source and destination screens. The Hero widget must have a common tag across both screens to link them together.

Example: Wrapping an Image in the Hero Widget
Source Page (First Screen)
import 'package:flutter/material.dart';
import 'second_screen.dart';

class FirstScreen extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("Hero Animation Example")),
      body: Center(
        child: GestureDetector(
          onTap: () {
            Navigator.push(
              context,
              MaterialPageRoute(builder: (context) => SecondScreen()),
            );
          },
          child: Hero(
            tag: 'profile-pic',
            child: ClipRRect(
              borderRadius: BorderRadius.circular(50),
              child: Image.network(
                'https://example.com/profile.jpg',
                width: 100,
                height: 100,
              ),
            ),
          ),
        ),
      ),
    );
  }
}
Implementation Details
The Hero widget is assigned a unique tag (profile-pic) that identifies it across screens.
The image is wrapped in ClipRRect for a circular effect.
A GestureDetector is used to detect taps and navigate to SecondScreen.
Step 3: Implement the Destination Page

On the destination page, the same Hero widget should be used with the identical tag. This ensures a smooth animation when navigating.

Destination Page (Second Screen)
import 'package:flutter/material.dart';

class SecondScreen extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("Hero Animation Destination")),
      body: Center(
        child: Hero(
          tag: 'profile-pic',
          child: ClipRRect(
            borderRadius: BorderRadius.circular(100),
            child: Image.network(
              'https://example.com/profile.jpg',
              width: 200,
              height: 200,
            ),
          ),
        ),
      ),
    );
  }
}
Implementation Details
The Hero widget again uses the same tag (profile-pic).
The image size is increased to enhance the transition effect.
Step 4: Navigate to the Destination Page

Use Navigator.push to transition to the destination page. The Hero animation automatically occurs when navigating between the screens.

Navigator.push(
context,
MaterialPageRoute(builder : (context) => SecondScreen ()),
)
Implementation Details
Navigator.push is used to transition to the second screen.
The Hero animation is triggered automatically when the transition occurs.
Credit : Aayush Kumar


Adding Semantics in Flutter Apps to enhance Accessibility
Adding Semantics in Flutter Apps

Semantics in Flutter apps add meaning to UI elements, enabling accessibility features like screen readers to interpret and convey information to users with disabilities.

Some Key Concepts:
Semantic Node: A node in the semantic tree that represents a piece of user interface.
Semantic Properties: Attributes that describe the meaning, function, or state of a widget.
Semantic Widgets: A Flutter widget used to annotate the widget tree with semantic information.
1. Identify the Widget Needing Semantics

Determine which widgets convey important information or enable interaction. Focus on:

Interactive elements: Buttons, text fields, sliders, switches.
Informative widgets: Images with descriptions, dynamic text.
Avoid semantics on decorative elements, unless they add functional meaning.
2. Implementing Semantics in an App
A. Adding Basic Semantics

Use the Semantics widget to provide labels and hints to interactive elements:

Semantics(
  label: 'Submit Button',
  hint: 'Double tap to submit the form',
  child: ElevatedButton(
    onPressed: () {
    //Submit form logic
},
    child: Text('Submit'),
  ),
)

Here, the ElevatedButton is wrapped with Semantics, offering a meaningful label and hint to screen readers.

B. Adding Custom Semantics Actions

Custom semantic actions enable screen readers to recognize and perform specific user-defined actions:

Semantics(
  customSemanticsActions: {
    CustomSemanticsAction( label: 'Custom action' ) : () {
      // Custom action logic
}
  child: MyCustomWidget( ) ,
)
C. Excluding Decorative Elements

Use ExcludeSemantics to remove unnecessary elements from the accessibility tree:

import 'package:flutter/material.dart';

Widget buildExcludedSemanticsImage() {
  return Column(
    mainAxisAlignment: MainAxisAlignment.center,
    children: [
      const Text(
        'This image is visible but ignored by screen readers:',
      ),
      const SizedBox(height: 10),
      const ExcludeSemantics(
        excluding: true,
        child: Image.asset('assets/decorative_image.png'),
      ),
    ],
  );
}

This prevents screen readers from announcing purely decorative elements.

D. Merging Semantics for Better Understanding

When multiple widgets represent a single logical element, use MergeSemantics:

MergeSemantics(
  child: Column(
    children: [
      Text('Username'),
      TextField(),
    ],
  ),
)

This example groups the Text label and TextField into a single logical element, improving accessibility for screen readers.

3. Use Key Semantics Properties
label: A concise description of the widget's purpose.
hint: Provides additional context or instructions.
value: Represents the current value of the widget (e.g., text field content).
button: Indicates that the widget acts like a button.
onTap, onLongPress, etc.: Define actions associated with the widget.
checked: For checkboxes or radio buttons, indicates their state.
selected: Indicates if the widget is currently selected.
enabled: Specifies whether the widget is interactive.
hidden: Hides the widget from accessibility services.
Example:
1. Creating a Custom Semantic:
import 'package:flutter/material.dart';

typedef VotdCallback = void Function();

Widget _buildSemanticButton({
  required VoidCallback onPressed,
  required IconData icon,
  String? label,
  String? hint,
}) {
  return Semantics(
    button: true,
    enabled: true,
    label: label,
    hint: hint,
    onTap: onPressed,
    child: Tooltip(
      message: label ?? '', // Handle null label
      child: IconButton(
        onPressed: onPressed,
        icon: Icon(icon),
        tooltip: label, 
      ),
    ),
  );
}
2. Using the Semantic Button Widget:
import 'package:flutter/material.dart';

class SemanticButtonExample extends StatefulWidget {
  const SemanticButtonExample({Key? key}) : super(key: key);

  @override
  State<SemanticButtonExample> createState() => _SemanticButtonExampleState();
}

class _SemanticButtonExampleState extends State<SemanticButtonExample> {
  void _editItem(int index) {
    // Your edit item logic here
    print('Editing item $index');
  }

  Widget _buildSemanticButton({
    required VoidCallback onPressed,
    required IconData icon,
    String? label,
    String? hint,
  }) {
    return Semantics(
      button: true,
      enabled: true,
      label: label,
      hint: hint,
      onTap: onPressed,
      child: Tooltip(
        message: label ?? '',
        child: IconButton(
          onPressed: onPressed,
          icon: Icon(icon),
          tooltip: label,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Semantic Button Example')),
      body: Center(
        child: _buildSemanticButton(
          onPressed: () => _editItem(1),
          icon: Icons.edit,
          label: 'Edit item 1',
          hint: 'Edit the 1st item in the shopping list',
        ),
      ),
    );
  }
}
Additional Tips
Use meaningful labels: Avoid redundant words like "image of" or "button for" as screen readers already announce the widget type.
Test accessibility: Use Flutter’s accessibility tools or screen readers to verify semantics.
Combine multiple semantics: For complex widgets, structure semantics to cover all elements effectively.
Credit : Aayush Kumar


Integrating Google APIs in Flutter Apps
Integrating Google APIs in Flutter Apps
Step 1: Pick the Desired API

Each Google API is available as a separate Dart library in the package:googleapis package. For the Google Drive API, the root class is DriveApi.

To use the Drive API, import the necessary package:

import 'package:googleapis/drive/v3.dart';
import 'package:googleapis_auth/auth_io.dart';

The DriveApi class provides access to the API and defines scopes for permissions. To request read-only access to the user's Google Drive, use DriveApi.driveReadonlyScope.

Step 2: Enable the API

To use Google APIs, you need:

A Google account
A Google Cloud Project
The Drive API enabled in your project

Go to the Google Cloud Console, create or select a project, and enable the Google Drive API.

Step 3: Authenticate the User

Use the google_sign_in package to authenticate users with their Google identity.

Add Dependencies

Add these dependencies to your pubspec.yaml:

dependencies:
  google_sign_in: ^5.0.4
  googleapis: ^9.2.0
  googleapis_auth: ^1.3.0
Authenticate with Google

Import the required package and set up Google Sign-In with the required scopes:

import 'package:google_sign_in/google_sign_in.dart';

final GoogleSignIn _googleSignIn = GoogleSignIn(
  scopes: [DriveApi.driveReadonlyScope],
);

Future<void> signInWithGoogle() async {
  final GoogleSignInAccount? account = await _googleSignIn.signIn();
  if (account != null) {
    print("User signed in: ${account.displayName}");
  }
}
Step 4: Obtain an Authenticated HTTP Client

Once the user is authenticated, obtain an authenticated HTTP client. This client is required to interact with Google APIs.

import 'package:extension_google_sign_in_as_googleapis_auth/extension_google_sign_in_as_googleapis_auth.dart';
import 'package:googleapis/drive/v3.dart'; // Import Drive API

Future<DriveApi?> getDriveApi() async {
  await googleSignIn.signIn(); 

  // Obtain authenticated client
  final client = await googleSignIn.authenticatedClient();

  // Return DriveApi instance if client is available, otherwise null
  return client != null ? DriveApi(client) : null; 
}
Step 5: Use the API

Once authenticated, you can use the DriveApi class to access Google Drive. Below is an example of listing the user’s Drive files:

Future<void> listGoogleDriveFiles() async {
  final client = await getAuthenticatedClient();
  final driveApi = DriveApi(client);

  final fileList = await driveApi.files.list();
  for (var file in fileList.files!) {
    print("Found file: ${file.name}, ID: ${file.id}");
  }
}

This will print the list of files stored in the user's Google Drive.

Credit : Aayush Kumar