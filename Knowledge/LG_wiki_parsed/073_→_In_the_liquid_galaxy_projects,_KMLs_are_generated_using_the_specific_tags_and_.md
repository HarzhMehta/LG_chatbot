# → In the liquid galaxy projects, KMLs are generated using the specific tags and functions and then uploaded on the Liquid Galaxy rigs on the requires slave machine by connecting using SFTPs.

→ In the liquid galaxy projects, KMLs are generated using the specific tags and functions and then uploaded on the Liquid Galaxy rigs on the requires slave machine by connecting using SFTPs.
→ In all the projects logos have to be displayed on the left-most slave machine while the KML balloons on the rightmost slave machine.
→ For uploading Logo on the left of LG rig:
Logo Example(From LaPalma VolTrack)


For a 5 rig setup, Logos are displayed on the 4th slave machine (leftmost)
For a 3 rig setup, logos are displayed on the 3rd slave machine(leftmost)


→ The ‘renderInSlave’ function contains a sample KML file which integrates rendered image to kml file.
→ opneLogoKML contains the generated Kml file rendered from the image URL in the <href> tag.
→ Then SSH command is executed using the client(must be initialized by connecting to the rig) and the Logo is uploaded.

  renderInSlave(context) async {
    try {
Int rigs=4;         //assuming 5 rig system
      String openLogoKML = '''
<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2" xmlns:gx="http://www.google.com/kml/ext/2.2" xmlns:kml="http://www.opengis.net/kml/2.2" xmlns:atom="http://www.w3.org/2005/Atom">
<Document>
 <name>LOGO</name>
 <open>1</open>
 <description>The logo it located in the bottom left hand corner</description>
 <Folder>
   <name>tags</name>
   <Style>
     <ListStyle>
       <listItemType>checkHideChildren</listItemType>
       <bgColor>00ffffff</bgColor>
       <maxSnippetLines>2</maxSnippetLines>
     </ListStyle>
   </Style>
   <ScreenOverlay id="abc">
     <name>VolTrac</name>
     <Icon>
       <href>https://raw.githubusercontent.com/VertikaBajpai/kml-images/master/logo_slave2.png</href>
     </Icon>
     <overlayXY x="0" y="1" xunits="fraction" yunits="fraction"/>
     <screenXY x="0" y="0.98" xunits="fraction" yunits="fraction"/>
     <rotationXY x="0" y="0" xunits="fraction" yunits="fraction"/>
     <size x="0" y="0" xunits="pixels" yunits="fraction"/>
   </ScreenOverlay>
 </Folder>
</Document>
</kml>
 ''';

      await _client!
          .execute("echo '$openLogoKML' > /var/www/html/kml/slave_$rigs.kml");
    } catch (e) {
      return Future.error(e);
    }
  }
Credit : Vertika Bajpai


Generating KML files using Flutter functions:

→ KML uses a tag-based structure with nested elements and attributes and is based on the XML standard.We can create Placemarks, Paths, Polygons on Google Earth if we know the standard data of the place. The commonly used tags which help to create KMLs to create visualization are <latitude>,<longitude> for placemarks, <LineString> for Paths.

→ Liquid Galaxy projects require us to create KML using functions which create tags from the given data.

In the code below KML class has been created which contains variables name and content. The class has a constructor which takes name and content as parameters. The class has a function mount() which returns the required KML in the form of String with the required tags.

In the below code ‘name’ is the title of the KML file and ‘content’ includes the tags which we want to add. If we want to generate KML we can simply create an object of the class giving the required parameters to constructor and run the function mount.

class KML {
  String name;
  String content;


  KML(this.name, this.content);


  mount() {
    return '''
<?xml version="1.0" encoding="UTF-8"?>
  <kml xmlns="http://www.opengis.net/kml/2.2" xmlns:gx="http://www.google.com/kml/ext/2.2" xmlns:kml="http://www.opengis.net/kml/2.2" xmlns:atom="http://www.w3.org/2005/Atom">
    <Document>
            <name>Network Links</name>
          <visibility>0</visibility>
          <open>0</open>
          <description>Network link example 2</description>
          <NetworkLink>
            <name>View Centered Placemark</name>
            <visibility>0</visibility>
            <open>0</open>
            <description>The view-based refresh allows the remote server to calculate
                the center of your screen and return a placemark.</description>
            <refreshVisibility>0</refreshVisibility>
            <flyToView>0</flyToView>
            <Link>
              <href>http://lg1/cgi-bin/viewCenteredPlacemark.py</href>
              <refreshInterval>2</refreshInterval>
              <viewRefreshMode>onStop</viewRefreshMode>
              <viewRefreshTime>1</viewRefreshTime>
            </Link>
          </NetworkLink>
      <name>$name</name>
        $content
    </Document>
  </kml>
''';
  }
}

If we want to add functions like orbit, flyTo we create functions which create specific tags for them.

In these functions the details of the location such as latitude, longitude, zoom factor, altitude, tilt angle are passed through arguments and the required tags are generated which are finally added to the KML in the ‘content’ parameter.

 static String orbitLookAtLinear(double latitude, double longitude,
          double altitude, double zoom, double tilt, double bearing) =>
      '<gx:duration>2</gx:duration><gx:flyToMode>smooth</gx:flyToMode><LookAt><longitude>$longitude</longitude><latitude>$latitude</latitude><altitude>$altitude</altitude><range>$zoom</range><tilt>$tilt</tilt><heading>$bearing</heading><gx:altitudeMode>relativeToGround</gx:altitudeMode></LookAt>';

  static String lookAtLinear(double latitude, double longitude, double altitude,
          double zoom, double tilt, double bearing) =>
      '<LookAt><longitude>$longitude</longitude><latitude>$latitude</latitude><range>$zoom</range><altitude>$altitude</altitude><tilt>$tilt</tilt><heading>$bearing</heading><gx:altitudeMode>relativeToGround</gx:altitudeMode></LookAt>';

To save KML file in downloads directory the following function is run where first the path of the downloads directory is saved in the savePath variable, then the KML file of type File is generated and stored in ‘file’ .The function takes in the file data as String and the filename (String) as parameters and finally an await function ‘writeAsString’ where the file data is written to the file in the try block.

static generateKML(data, filename) async {
    try {
      var savePath = (await DownloadsPath.downloadsDirectory())?.path;
      final file = File("$savePath/$filename.kml");
      await file.writeAsString(data);
      return file;
    } catch (e) {
      if (kDebugMode) {
        print("Error in generateKML ${e}");
      }
    }
  }

Now this KML file is uploaded on the Rig by sending SSH commands through client using the below function

  uploadKml(File inputFile, String filename) async {
    SSHClient client = SSHClient(
      await SSHSocket.connect(_host, int.parse(_port)),
      username: _username,
      onPasswordRequest: () => _passwordOrKey,
    ); 
    final sftp = await client.sftp();
    double anyKindofProgressBar;
    final file = await sftp.open('/var/www/html/$filename',
        mode: SftpFileOpenMode.create |
            SftpFileOpenMode.truncate |
            SftpFileOpenMode.write);
    var fileSize = await inputFile.length();
    await file.write(inputFile.openRead().cast(), onProgress: (progress) {
      anyKindofProgressBar = progress / fileSize;
    });
Credit : Vertika Bajpai


SetRefresh function:


→ This commands adds a network link that refreshes the slave LG’s every 2 seconds

→ It is helpful when we send KML to slave for Baloons or Logos

→ In this function, under the try block a for loop is run for all the slaves machine which runs a SSH command where all the slave machines are refreshed to ensure that any Kml that has been sent through the SSH commands gets displayed within 2 seconds.

→ The function executes a SSH command where client(initialized while connecting) is executed, using the URLs generated in search and replace variables in the command and hence displaying the KMLs immediately rather than rebooting or relaunching the entire rig.

setRefresh() async {


    try {
       final socket = await SSHSocket.connect(
        _host,
        int.parse(_port),
      );
      print('Step 1 success');
      bool isAuthenticated = false;


      _client = SSHClient(socket,
          username: _username,
          onPasswordRequest: () => _passwordOrKey,
          onAuthenticated: () {
            isAuthenticated = true;
          },
          keepAliveInterval: const Duration(seconds: 3600000000));


      for (var i = 2; i <= int.parse(_numberOfRigs); i++) {
        String search = '<href>##LG_PHPIFACE##kml\\/slave_$i.kml<\\/href>';
        String replace =
            '<href>##LG_PHPIFACE##kml\\/slave_$i.kml<\\/href><refreshMode>onInterval<\\/refreshMode><refreshInterval>2<\\/refreshInterval>';


        await _client?.run(
            'sshpass -p $_passwordOrKey ssh -t lg$i \'echo $_passwordOrKey | sudo -S sed -i "s/$replace/$search/" ~/earth/kml/slave/myplaces.kml\'');
        await _client?.run(
            'sshpass -p $_passwordOrKey ssh -t lg$i \'echo $_passwordOrKey | sudo -S sed -i "s/$search/$replace/" ~/earth/kml/slave/myplaces.kml\'');
    }
}
catch(e)
{ 
print(e);
}
}
Credit : Vertika Bajpai


Integrating and Managing a CSV-Based Database in Flutter

References : https://github.com/LiquidGalaxyLAB/Smart-City-Dashboard/tree/main/lib

Step 1: Data Preparation
Compile your data into a CSV file with all required fields. Store this CSV in a data folder within your Flutter project's structure.

Step 2: Utilize the CSV Package
Incorporate the csv package into your pubspec.yaml to facilitate CSV data handling in Flutter.

Step 3: Develop a CSV Parser
Craft a csv_parser.dart file in your project.
Implement parsing functionality to transform CSV into lists, utilizing CsvToListConverter:


Step 4: Implement Downloadable Content
Create a DownloadableContent class to manage dynamic CSV content, specifying URLs and filenames for downloads:


Step 5: Load CSV Data
In your Flutter app, asynchronously load CSV data, specifically highlighting the use of DownloadableContent for dynamic data sourcing:

Credit : Ashutosh Srivastava