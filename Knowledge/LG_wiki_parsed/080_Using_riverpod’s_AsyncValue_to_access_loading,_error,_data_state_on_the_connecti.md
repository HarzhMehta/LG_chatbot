# Using riverpod’s AsyncValue to access loading, error, data state on the connection screen.

Using riverpod’s AsyncValue to access loading, error, data state on the connection screen.

Riverpod offers AsyncValue class which has three states which are loading, error and data. Which can be accessed by AsyncData,ASyncValue.loading(),AsyncValue.error(),

Dependencies: flutter_riverpod, riverpod_annotation, riverpod_generator, build_runner

Code:

@Riverpod(keepAlive: true)

/// [keepAlive] is set to true to cache the data for the current session
class ConnectToLG extends _$ConnectToLG {
  @override
  //build method which returns initial value of the provider
  Future<bool> build() async {
    return false;
  }


  Future<bool> connect(
      String userName, String host, int port, String password) async {
    try {
      //extract loading state while performing asynchronous tasks
      state = const AsyncValue.loading();
      ref.read(clientProvider.notifier).state = SSHClient(
          await SSHSocket.connect(host, port,
              timeout: const Duration(seconds: 5)),
          username: userName,
          onPasswordRequest: () => password,
          );


      ///update the [state] if result is true
      //this sets the return value to true which was initially false
      state = const AsyncData(true);
      ref.read(isConnectedProvider.notifier).setState(true);
      return true;
    } on SocketException catch (e) {
      ///return state as false on error
      state = const AsyncValue.data(false);
      ref.read(isConnectedProvider.notifier).setState(false);
      return false;
    }
  }
}

Presentation side: Watch the provider

final connectToLgProvider = ref.watch(connectToLGProvider);

Now access the states using .when()

Center(
    child: connectToLgProvider.when(
        data: (data) => Text( isConnected ? 
     'Disconnect' : 'Connect'),
error: (e, stc) => Text(e.toString()),loading:()=>CircularProgressIndicator(color:Colors.white)

Credit : Shahzeel Ansari