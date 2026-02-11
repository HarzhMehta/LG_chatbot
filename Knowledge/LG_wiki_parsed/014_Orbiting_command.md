# Orbiting command

Orbiting command

Have you wondered how the lg rig starts orbiting about a given location? Well, lets get into it step by step.

Understanding the code: Let’s start with the code itself and branch out to different topics as we know. This is the code for the somewhat daunting task:


The client connection portion has been discussed earlier, so we should shift to the cleanKML() function. What is a KML?

KML Stands for keyhole markup language. In simple terms, it's a file that Google Earth understands. KML files could be made for a particular location specifying the latitude, longitude, tilt altitude, etc. Such files tell Google Earth what it must do. In our scope, we now have a simple idea: if we can put a KML file onto our master, our Google Earth would work as intended.

Here, the cleanKML function is used to erase any previous data stored in the master so that there is no mismatch between the location specified and the place Google Earth takes us. This is what a KML file looks like.


Next, we observe something called the Orbit Entity and LookAtEntity. LookAtEntity helps us represent a specific viewpoint with the help of geographical data. It includes functions to return KML tags with the data. It also has functions to convert objects to map and vice versa. The ObjectEntity class has functions to retrieve data from the LookAtEntity class and put it in a string. The string is then passed to the buildOrbit function to wrap the content inside a KML document structure.

Putting our attention back to the code, the kml file, once returned, is then uploaded to the master computer. Before that, we have some standard functions like makeFile, which is used to create a file. Once the file is uploaded, let’s look at the uploadKML function.


Here, besides the initial standard code, what is important to us is If (task == “Task_Orbit”) “Task_Orbit” is the name of the kml file created. It is then loaded using the LoadKML function.


The loadKML function utilises the bgeinOrbititng method.


The beginOrbiting function executes this command on the terminal of the master, which loads up the kml, and if everything is done correctly, Google Earth starts.

Once the KML files have been loaded, there are functions like startOrbit and stopOrbit to start and stop, respectively.

Credit : Prithvi Dutta