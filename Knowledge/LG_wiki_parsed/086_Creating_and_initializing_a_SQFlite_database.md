# Creating and initializing a SQFlite database

Creating and initializing a SQFlite database

SQFlite is a powerful plugin for integrating a SQLite database into Flutter applications. With SQFlite, a developer can efficiently store and manage data locally on a user’s device.

Getting Started
Before diving into the implementation, ensure that you have Flutter installed and a Flutter project set up.

1 - Add SQFlite dependency: Start by adding SQFlite dependency in your ‘pubspec.yaml’ file. It should look something like this:


2 - Run ‘flutter pub get’: After adding the dependencies, run ‘flutter pub get’ in your terminal or Android Studio to download and install the package.

Creating the Database
Now let’s create a SQLite database by using SQFlite in your application. Firstly, you need to import the SQFlite package into the file where you’ll define the database. Import the path package as well. Use the line

import 'package:path/path.dart';
import 'package:sqflite/sqflite.dart';

Next, create a DataBaseService class with 4 functions. It should look something like this:

class DataBaseService {
 Database? _database;


 Future<Database> get database async {
   if (_database != null) {
     return _database!;
   }
   _database = await _initialize();
   return _database!;
 }


 Future<String> get fullPath async {
   const name = 'yourdbname.db';
   final path = await getDatabasesPath();
   return join(path, name);
 }


 Future<Database> _initialize() async {
   final path = await fullPath;
   var database = await openDatabase(path,
       version: 1, onCreate: create, singleInstance: true);
   return database;
 }


 Future<void> create(Database database, int version) async {
   yourDB.create() //you must have created a db class
 }
}

This database service will work in complementarity with your own DB class, which is shown in the following entry: link to following entry

Finally, you will need to ensure the DBService exists in main. It should look like this:

Future<void> main() async {
 sqfliteFfiInit();
 databaseFactory = databaseFactoryFfi;


 WidgetsFlutterBinding.ensureInitialized();
 final dbService = DataBaseService();
 Database database = await dbService.database;
}

Conclusion:
These have been the steps to create and initialize a database to your flutter project. Even though this database is still empty. In link to entry you’ll find how to create the different tables and setting the database operations and functions to make them callable from your main app.

Credit : Davit Mas