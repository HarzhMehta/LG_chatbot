# Topic 1: setRefresh for slaves to show logos

Topic 1: setRefresh for slaves to show logos

A Liquid Galaxy setup consists of a master machine and multiple slaves, occasional issues may arise where KML content fails to display on the slave screens despite being sent. This phenomenon often requires a reboot of the entire rig for the content to appear. So whenever some data is sent to slave_x.kml it does not reflect in the system. To address this, a function called setRefresh can be implemented. This function automatically refreshes the Liquid Galaxy system at specified intervals, ensuring that any sent data, such as legends and logos on slave screens, is consistently displayed without the need for any manual intervention.

Code:

setRefresh() async {
    for (var i = 2; i <= int.parse(_numberOfRigs); i++) {
      String search = '<href>##LG_PHPIFACE##kml\\/slave_$i.kml<\\/href>';
      String replace =
          '<href>##LG_PHPIFACE##kml\\/slave_$i.kml<\\/href>
<refreshMode>onInterval<\\/refreshMode><refreshInterval>2<\\/refreshInterval>';

      await _client?.execute(
          'sshpass -p $_passwordOrKey ssh -t lg$i \'echo $_passwordOrKey |sudo -S sed -i "s/$replace/$search/"~/earth/kml/slave/myplaces.kml\'');
      await _client?.execute(
          'sshpass -p $_passwordOrKey ssh -t lg$i \'echo $_passwordOrKey |
				 sudo -S sed -i "s/$search/$replace/" ~/earth/kml/slave/myplaces.kml\'');
    }
 }

If this technique does not work or if any content is not shown on the slave machines altogether then you should make sure whether the slave machines are refreshed periodically or not through the virtual machines. It can be done as follows:

1 - First, click on the “View” tab on the top navigation pane and enable the sidebar


2 - Go to the Solo KML under KML sync and open its properties.


3 - Go to the “Refresh” tab in properties and update the field to “Periodically” and then click on OK and disable the sidebar again.


The default value is 4 seconds, but you can change it as per requirement.

Credit : Manas Dalvi