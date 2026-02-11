# Creating and representing large orbits in the Liquid Galaxy

Creating and representing large orbits in the Liquid Galaxy
About

The aim of this research is to determine how far orbits can be handled and comfortably displayed on Google Earth.

Representation

To represent the orbit, I downloaded the orbit data (TLE) from N2YO.com, generated the KML file from it and uploaded it to Google Earth Pro 7.3.6.9750 (64-bit).

Results

After some testing, I found out that the maximum altitude of an orbit displayed on Google Earth is approximately 36.000 km (~22.369 miles).

In this research all altitude values are considered Absolute type. Let's look at the Graveyard orbit below, which has an altitude of 36.050 km.


Graveyard Orbit

This is because the camera altitude can reach a maximum of 63.000 km and cannot be extended natively in Google Earth.

Considerations

So now we understand that orbits can be represented at an altitude of approximately 36.000 km. It's important to keep in mind that this value may vary due to altitude changes during the orbit. Let's take the GPS orbit as an example:


NAVSTAR 81 (USA 319) (GPS)
In the elevation profile, we can see the variations in elevation over time.

Another example (QZSS orbit)


QZS-4 (MICHIBIKI-4)
With that, we can represent all orbits in a realistic way (keeping in mind the altitude limits).

That’s all!
written by Mattia Baggini

Credit : Mattia Baggini