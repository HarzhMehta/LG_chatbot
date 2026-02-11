# How to Orbit around a particular coordinate?

How to Orbit around a particular coordinate?

To answer this question, let's start with what we actually mean by “orbit around a particular coordinate”. This refers to the capability of a system to move and rotate around a specific point in a virtual environment, in a controlled manner. Take help of the following code to understand and implement this feature:


Here in the following code, the function orbitPlay() is intended to start an orbit movement around a specific point on the map. It sets a boolean variable orbitPlaying to true to indicate that the orbit animation is in progress. Then, it executes a series of SSH commands to move the map in a circular motion by adjusting the bearing value in each step.The flyTo() function is used to reset the view to its initial position after completing the orbit. Key parameters such as latitude, longitude, zoom level, tilt angle, and bearing are manipulated to control the view's orientation throughout the orbit. In this function the lookAtLinear() method from the KMLMakers class is used to generate the appropriate SSH command for moving the map to the specified location.


Now the function flyToOrbit()is responsible for sending SSH commands to the server to move the map to a specific location with a given zoom level, tilt, and bearing.


The function flyToOrbit() uses the orbitLookAtLinear() method from the KMLMakers class to generate the appropriate command.


To summarise, flyTo() and flyToOrbit() functions use SSH commands to adjust the view's position and orientation within the Liquid Galaxy environment based on specified latitude, longitude, zoom level, tilt angle, and bearing, enabling controlled movement and orbiting around a point of interest. Also, the orbitLookAtLinear() method generates KML commands for the Liquid Galaxy system, dictating the precise parameters for orbiting around a specific location, ensuring smooth and accurate navigation during the orbiting process.

I hope that helped, Happy Coding!

Credit : Saumya Bhattacharya