# Integration of Local Database ( Using Hive )

Integration of Local Database ( Using Hive )

While writing an app that needs to persist and query large amounts of data on the local device,we consider using a database instead of a local file or key-value store. In general, databases provide faster inserts, updates, and queries compared to other local persistence solutions.

No SQL Database - NoSQL databases (aka "not only SQL") are non-tabular databases and store data differently than relational tables. NoSQL databases come in a variety of types based on their data model. The main types are document, key-value, wide-column, and graph. They provide flexible schemas and scale easily with large amounts of data and high user loads.

We can use Hive, which is a lightweight and fast NoSQL database that can be used to store data in Flutter applications.

Using Hive Database :

Initializing Hive
Initializing Hive with a valid directory in app files or we can also provide a subdirectory:

await Hive.initFlutter();

Opening a Box
All of the data is stored in boxes.\

var box = await Hive.openBox('testBox');

Read & Write
Hive supports all primitive types, List, Map, DateTime, BigInt and Uint8List.

import 'package:hive/hive.dart';

void main() async {
  //Hive.init('somePath') -> not needed in browser

  var box = await Hive.openBox('testBox');

  box.put('name', 'David');
  
  print('Name: ${box.get('name')}');
}
Credit : Vivek Maurya


Acknowledgment:


Acknowledgment:

I want to thank Yash for their helpful video called "The art of writing good proposals and work logs for Google Summer of Code". The ideas shared in the video have really helped me and I decided to write them so that anyone can access any part of the video easily. I appreciate learning from them.




Introduction

First thing you will need to take a look on the Master proposal GSoC 2024 for Liquid Galaxy project - Google Docs\ And here are some good things to include are:

UML diagrams\
Worklogs\
Roadmap\
Timeline\

General Ideas when writing your proposal: (Text in bold from the slide, a normal one are notes taken from what he said) Be creative with your content and presentation (Have some sort of graphical representation, use cases, add your own expansion for the idea that is written in the idea list) Showcase your LG rig and the p.o.c of the idea in the proposal docs (Proof your understanding for the lg rig) Mention the GSOC Timeline and how you will follow it (write what you are going to do in the given period, tell how much work you will be done with in the first, second period, how much testing and finding bugs you will spend) Show all your planning and demonstrations (attach screenshots) Look for the projects already developed under the github page(link) to familiarize yourself with the codebase before you start writing (Familiarize yourself with the codebase, how to setup a connection with lg, …) Lastly, stay in touch with your mentors and admins for guidance (The most important, communication is the key)

Some additional note: Make sure to add some figma(or other design software) UI samples screens of how you imagine your application to look like. Be active in the community and ask for any changes or suggestions needed in your proposal. (Strictly follow the timeline)

GSOC 2024 Timeline

January 22 - 18:00 UTC Mentoring organizations can begin submitting applications to Google February 6 - 18:00 UTC Mentoring organization application deadline February 6 - 20 Google program administrators review organization applications February 21 - 18:00 UTC List of accepted mentoring organizations published February 22 - March 18 Potential GSoC contributors discuss application ideas with mentoring organizations March 18 - 18:00 UTC GSoC contributor application period begins April 2 - 18:00 UTC GSoC contributor application deadline April 24 - 18:00 UTC GSoC contributor proposal rankings due from Org Admins May 1 - 18:00 UTC Accepted GSoC contributor projects announced May 1 - 26 Community Bonding Period | GSoC contributors get to know mentors, read documentation, get up to speed to begin working on their projects May 27 Coding officially begins! July 8 - 18:00 UTC Mentors and GSoC contributors can begin submitting midterm evaluations July 12 - 18:00 UTC Midterm evaluation deadline (standard coding period) July 12 - August 19 Work Period | GSoC contributors work on their project with guidance from Mentors August 19 - 26 - 18:00 UTC Final week: GSoC contributors submit their final work product and their final mentor evaluation (standard coding period) August 26 - September 2 - 18:00 UTC Mentors submit final GSoC contributor evaluations (standard coding period) September 3 Initial results of Google Summer of Code 2024 announced

The art of writing a good proposal.

It is the key to be selected for GSOC, it highlights how much you know about the organization

Always make a copy of LG master doc mentioned at the beginning Indexing - Add a table of contents Describe your background - And your Interests! Project Description - Your Roadmap (How much time do you think it will take u) Create good mockups (In the project idea list on the website you have a chance to see those project, start on figma) Add some Uses Cases (Add significant real life examples, that help real people) UML diagrams are welcomed (Explained later in the document) Techstack and linked technologies (Examples are added later in the document) And most importantly, the timeline

Unified Modeling Language

What is UML? It is a general-purpose visual modeling language that is intended to provide a standard way to visualize the design of a system. (It’s a set of rules specifically for drawing diagrams)

Refer to this link for example: Examples of UML diagrams - use case, class, component, package, activity, sequence diagrams, etc. (uml-diagrams.org)

I found these cool online tool, maybe it’s helpful for you: Online UML Diagram Tool (visual-paradigm.com)

Yash in the video was explaining a use case on how the user can create a connection for LG rig: refer to minute 14:00 in the video The good thing about UML it’s easy and no need to master the design and you will find many videos to help you with that

Adding screenshots and sources Collect necessary information to verbally make your proposal an accurate depiction of the actual work you will do and the tech stack you will make use of in your application (To make that, first you need to make a background research) Craft your proposal in a way that it has complete information on what you are planning to do The information you write will help the organization know if you thoroughly understand the FSOC project you have applied for. (You should show that you understand every detail of the project to be selected) Example of a screenshot from Yash’s previous app

WorkLogs How to document your work? This is something you do after being selected, but it’s always better to start early so continue reading this section don’t waitt!!!!

Example form Yash’ worklogs

You will be using a google sheet, and you write every work you do everyday. Bugs and solution What you will be doing next week … It helps the mentors to give you solutions a help

Credit : Rofayda Bassem