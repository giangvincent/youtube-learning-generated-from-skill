# Practice — Lesson 0001

<!-- group:q -->
## Questions

1. System design is about data, its channel, creation, flow and storage.
2. the simplest component flow is User's action and data -> Application and then processing -> store what processed to Database and back again. As the system grows, you are adding caching, search database, message queue
3. They are data, diagram and failure
4. Because it is what a good system design should be looked like. The system design is mean for scaling and a good failure handling, so that the system can operate properly, without reinvent again.
5. I don't know

<!-- group:w -->
## Writing task

User input their post -> App receive the input and process -> the data is good -> save to DB -> return what was processed to App -> the feed show the post
If the data is bad -> App reject -> show the user message.
Feed that showed the post save the post in caching, for next time no need to request for the same post from DB.
