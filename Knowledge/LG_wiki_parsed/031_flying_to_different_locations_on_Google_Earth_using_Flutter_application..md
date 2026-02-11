# flying to different locations on Google Earth using Flutter application.

flying to different locations on Google Earth using Flutter application.

Make sure your application is Connected to your LG environment.






A good programming practice is creating functions and taking the necessary information as formal parameters so that the task can be performed multiple times without rewriting the code.
Create two functions

1 - The first function will be holding the necessary code for calling the command to fly to a location using the information like latitude, longitude, zoom, tilt, heading. The function return type will be Future<SSHSession?>

2 - The second function will be holding the necessary code for returning the required KML to be passed in the command line called in the first function. The function return type will be String

For error handling, try-catch block is your best friend.

Here are the snippets of the two function for reference:
→ Function for calling the command to fly to a given latitude and longitude of a location.

Future<SSHSession?> GoTo(
   double latitude,double longitude, double zoom,double tilt,double heading
   ) async {
 try {
   final executeResult = await client!.execute(
       'echo "flytoview=${getKML(latitude, longitude, zoom, tilt, heading)}" > /tmp/query.txt'
   );
   return executeResult;
 } catch (e) {
   return null;
 }
}

→ Function to get the KML to be passed in the command line of the GoTo function.

String getKML(double latitude, double longitude,
   double zoom, double tilt, double heading) {
 return '<gx:duration>1.2</gx:duration><gx:flyToMode>smooth</gx:flyToMode><LookAt><longitude>$longitude</longitude><latitude>$latitude</latitude><range>$zoom</range><tilt>$tilt</tilt><heading>$heading</heading><gx:altitudeMode>relativeToGround</gx:altitudeMode></LookAt>';
}


double latitude - The latitude of the location.
double longitude - The longitude of the location.
double zoom - The distance from the surface.
double tilt - It represents the viewing direction i.e. the literal tilt.
double heading - It also represents the viewing direction i.e. where to head to.
client is the SSHClient instance from dartssh2 library.

Credit : Satwik Mohan