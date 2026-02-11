# How to pin a place with a KML Balloon?

How to pin a place with a KML Balloon?

Why not ask what is a KML Balloon first? A KML Balloon is a graphical element used to display information or content, typically associated with a specific location on a map , often appearing as a pop-up window when clicked or hovered over.


Now to answer how we can pin a place with a KML Balloon let's go through the following code:


Now here in the above code the function placeMaker requires a double value latitude (lat) and longitude (long) along with a String value name (name of the place) as input. A Placemark tag represents the marker on the map. Inside it, there's a name element that specifies the name of the place. There's also a Point tag that defines the coordinates of the place using the lat and long parameters. A description tag provides information about the place. This information includes an HTML-formatted description containing the name of the place. The Style tag is used to give style to the balloon. Here in the Style tag any HTML data which we want to display can be inserted using the CDATA Section.

To render the kml balloon in the rightmost rig we can take help of the following code:


Here in the above code, renderInSlave is a function that takes context, the rig number (here that is defined in the variable rightmostRigProvider) where the balloon should be displayed and the Kml function - placeMaker which is responsible for showing the kml data.


This method is expected to execute a command remotely on the slave node. In this case, the command being executed is "echo '$kml' > /var/www/html/kml/slave_$slaveNo.kml", which writes the kml content to a file named slave_$slaveNo.kml in the specified directory on the slave node.

That's all, the above procedure will pin a place with a KML Balloon. Happy Coding!

Credit : Saumya Bhattacharya