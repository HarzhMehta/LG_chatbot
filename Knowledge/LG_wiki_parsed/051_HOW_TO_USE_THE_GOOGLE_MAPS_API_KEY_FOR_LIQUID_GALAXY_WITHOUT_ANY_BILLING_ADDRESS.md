# HOW TO USE THE GOOGLE MAPS API KEY FOR LIQUID GALAXY WITHOUT ANY BILLING ADDRESS

HOW TO USE THE GOOGLE MAPS API KEY FOR LIQUID GALAXY WITHOUT ANY BILLING ADDRESS

What is an API Key?

→ An application programming interface (API) key is a unique code or password that allows one software application to talk to another. It's a way for developers to control access to their web services or data by providing a unique key to users or other programs.

→ It is used for;

1 - Access Control
2 - Act as a form of identification
3 - enabling secure communication, and for many more usages

Use of Google Maps API key:

→ With a Google Maps API key, you can embed interactive maps on your Liquid Galaxy Apps, allowing your apps to access the Google Maps integration features.

So now let's move on to creating the API key:

1 - Open your Browser, go to Google Cloud, Log in with your account, and click " Console " in the top-right corner.

2 - Then Click on “Select a project.”

3 - After this, a pop-up will come up and then click on “new project.”

4 - Now, provide a project name, then click on Create.

5 - After creating the project, go to Sidebar > Cloud Overview > Dashboard.

6 - After navigating to Dashboard, you'll see your Project; after that, just select your project.

7 - To enable your API key without any billing address, go to sidebar > APIs and Services > Enabled APIs and Services.

8 - Then click on “ + ENABLE APIS AND SERVICES.”

9 - Then, search for “Maps SDK for Android”, click on that, and enable it.



10 - Then it will ask for Account information >> click on “agree & continue” >> then it will ask for card information, but you don't need to provide such kind of information; just click on continue. Then Go to Sidebar > APIs and Services > Credentials

11 - Then Go to Sidebar > APIs and Services > Credentials

12 - On the Credentials page, click on “ + CREATE CREDENTIALS”

13 - Then Click on “API Key”

14 - Now, Just copy your API Key to use it.

15 - And then BOOOOOMMM!!! Finally!! You have now successfully created a Google Maps API Key without any billing address.

16 - At last, to integrate it with your Flutter app, you first need to add the Google Maps Package to your Flutter project, and then, Go to your Flutter project files >> Android >> App >> src >> main >> AndroidManifest.xml In that file, just add this code :

<manifest…..
    <application…..
<meta-data 
android:name= "com.google.android.geo.API_KEY"   android:value="AIzaSyAU_4sYuEglAZhidQW3d-fhDDC8RiqHX_M"/>
    </application>

**Just Replace your API Key on “android:value”, and it's done…..

Credit : Baikuntha B Bihari