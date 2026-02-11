# Agile Software Development

Agile Software Development

Introduction

1 - Software products must be brought to market quickly so rapid software development and delivery is essential.
2 - Virtually all software products are now developed using an agile approach.
3 - Agile software engineering focuses on delivering functionality quickly, responding to changing product specifications, and minimizing development overheads.
4 - A large number of ‘agile methods’ have been developed.
→ There is no ‘best’ agile method or technique.
→ It depends on who is using the technique, the development team, and the type of product being developed
5 - Plan-driven development evolved to support the engineering of large, long-lifetime systems (such as aircraft control systems) where teams may be geographically dispersed and work on the software for several years.
→ This approach is based on controlled and rigorous software development processes that include detailed project planning, requirements specification and analysis, and system modeling.
→ However, plan-driven development involves significant overheads and documentation and it does not support the rapid development and delivery of software.
6 - Agile methods were developed in the 1990s to address this problem.
→ These methods focus on the software rather than its documentation, develop software in a series of increments, and aim to reduce process bureaucracy as much as possible.

The Agile Manifesto

We are uncovering better ways of developing software by doing it and helping others to do it. Through this work, we have come to value:
→ individuals and interactions over processes and tools.
→ working software over comprehensive documentation.
→ customer collaboration over contract negotiation.
→ responding to change over following a plan.

While there is value in the items on the right, we value the items on the left more.

Incremental development
1 - All agile methods are based on incremental development and delivery.
2 - Product development focuses on the software features, where a feature does something for the software user.
3 - With incremental development, you start by prioritizing the features so that the most important features are implemented first.
→ You only define the details of the feature being implemented in an increment.
→ That feature is then implemented and delivered.
4 - Users or surrogate users can try it out and provide feedback to the development team. You then go on to define and implement the next feature of the system.

Incremental development activities
1 - Choose features to be included in an increment
→ Using the list of features in the planned product, select those features that can be implemented in the next product increment.
2 - Refine feature descriptions
→ Add detail to the feature descriptions so that the team has a common understanding of each feature and there is sufficient detail to begin implementation.
3 - Implement and test
→ Implement the feature and develop automated tests for that feature that show that its behavior is consistent with its description.
4 - Integrate features and test
→ Integrate the developed feature with the existing system and test it to check that it works in conjunction with other features.
5 - Deliver system increment
→ Deliver the system increment to the customer or product manager for checking and comments. If enough features have been implemented, release a version of the system for customer use.

Agile development principles

1 - Involve the customer
→ Involve customers closely with the software development team. Their role is to provide and prioritize new system requirements and to evaluate each increment of the system.
2 - Embrace change
→ Expect the features of the product and the details of these features to change as the development team and the product manager learn more about it. Adapt the software to cope with changes as they are made.
3 - Develop and deliver incrementally
→ Always develop software products in increments. Test and evaluate each increment as it is developed and feedback required changes to the development team.
4 - Maintain simplicity
→ Focus on simplicity in both the software being developed and in the development process. Wherever possible, do what you can to eliminate complexity from the system.
5 - Focus on people, not things
→ Trust the development team and do not expect everyone to always do the development process in the same way. Team members should be left to develop their own ways of working without being limited by prescriptive software processes.

Extreme programming
1 - The most influential work that has changed software development culture was the development of Extreme Programming (XP).
2 - Extreme programming focused on 12 new development techniques that were geared to rapid, incremental software development, change, and delivery.
3 - Some of these techniques are now widely used; others have been less popular.

Extreme programming practices

Scrum
Software company managers need information that will help them understand how much it costs to develop a software product, how long it will take, and when the product can be brought to market.
Plan-driven development provides this information through long-term development plans that identify deliverables - items the team will deliver and when these will be delivered.
Plans always change so anything apart from short-term plans is unreliable.
Scrum is an agile method that provides a framework for agile project organization and planning. It does not mandate any specific technical practices.

Scrum terminology


Key roles in Scrum
1 - The Product Owner is responsible for ensuring that the development team is always focused on the product they are building rather than diverted into technically interesting but less relevant work.
→ In product development, the product manager should normally take on the Product Owner role.
2 - The ScrumMaster is a Scrum expert whose job is to guide the team in the effective use of the Scrum method. The developers of Scrum emphasize that the ScrumMaster is not a conventional project manager but is a coach for the team. They have authority within the team on how Scrum is used.
→ In many companies that use Scrum, the ScrumMaster also has some project management responsibilities.

Scrum and sprints
1 - In Scrum, software is developed in sprints, which are fixed-length periods (2 - 4 weeks) in which software features are developed and delivered.
2 - During a sprint, the team has daily meetings (Scrums) to review progress and to update the list of incomplete work items.
3 - Sprints should produce a ‘shippable product increment’. This means that the developed software should be complete and ready to deploy.

Scrum cycles


1 - The input to the process is the product backlog. Each process iteration produces a product increment that could be delivered to customers.

2 - The starting point for the Scrum sprint cycle is the product backlog—the list of items such as product features, requirements, and engineering improvement that have to be worked on by the Scrum team. The initial version of the product backlog may be derived from a requirements document, a list of user stories, or other descriptions of the software to be developed.

3 - The whole team is then involved in selecting which of the highest priority items they believe can be completed. They then estimate the time required to complete these items. To make these estimates, they use the velocity attained in previous sprints, that is, how much of the backlog could be covered in a single sprint. This leads to the creation of a sprint backlog—the work to be done during that sprint. The team self-organizes to decide who will work on what, and the sprint begins.

4 - During the sprint, the team holds short daily meetings (Scrums) to review progress and, where necessary, to re-prioritize work. During the Scrum, all team members share information, describe their progress since the last meeting, bring up problems that have arisen, and state what is planned for the following day.

5 - At the end of each sprint, there is a review meeting, which involves the whole team. This meeting has two purposes. First, it is a means of process improvement. The team reviews the way they have worked and reflects on how things could have been done better. Second, it provides input on the product and the product state for the product backlog review that precedes the next sprint.

Agile activities
Scrum does not suggest the technical agile activities that should be used. However, I think two practices should always be used in a sprint.
1 - Test automation\ → As far as possible, product testing should be automated. You should develop a suite of executable tests that can be run at any time.
2 - Continuous integration
→ Whenever anyone makes changes to the software components they are developing, these components should be immediately integrated with other components to create a system. This system should then be tested to check for unanticipated component interaction problems.

Code completeness checklist in Agile

Reviewed
The code has been reviewed by another team member who has checked that it meets agreed coding standards, is understandable, includes appropriate comments, and has been refactored if necessary.

Unit tested
All unit tests have been run automatically and all tests have executed successfully.

Integrated
The code has been integrated with the project codebase and no integration errors have been reported.

Integration tested
All integration tests have been run automatically and all tests have executed successfully.

Accepted
Acceptance tests have been run if appropriate and the product owner or the development team have confirmed that the product backlog item has been completed.

References
1 - Software Engineering 10th edition by Ian Sommerville
→ Chapter 3: Agile Software Development

2 - The Scrum Guide by Ken Schwaber & Jeff Sutherland

Credit : Peter Atef