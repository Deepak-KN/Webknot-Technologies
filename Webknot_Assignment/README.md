# Campus Event Management API - Webknot Technologies Assignment
**By: Deepak KN**
## My Understanding of the Project
In this project, I created a backend system that can be used for college events.
The idea was simple: students should be able to join events, mark their attendance, and also give feedback.
Later, reports can be generated to see which event had more students, how many events a student joined, and who are the most active participants.

While working on this, I got hands-on practice with database design and writing API endpoints. I tested everything using Postman which helped me see the results clearly.
I also learned the use of different API methods like POST for creating, PUT for updating, and GET for fetching data.
From the responses, I understood the meaning of status codes like 200 OK and 201 Created, which confirm if the request was successful.
---

## Design Choices I Made

* **Language & Framework:**I used Python with Flask since it is simple and quick for making APIs. It worked well for me in this small prototype.
* **Database:** I used SQLite as the database. The main reason was that it's built directly into Python and doesn't require a separate server, which makes the project easy to set up and run anywhere.
* **API Structure:**I kept separate endpoints for each action, like `/register` and `/attendance`, so that it’s easier to understand and test.
---

## How to Set Up and Run This Project

1.  Ensure you have Python 3 installed on your computer.
2.  Open a terminal and install the required library: `pip install Flask`
3.  Navigate to the project directory in the terminal.
4.  Run the server with the command: `python app.py`
5.  The API will now be running on `http://127.0.0.1:5000`.
---

## How to Test the API Endpoints

You can use a tool like Postman to test the API.

* `POST /register`: Registers a student. Body: `{ "student_id": 1, "event_id": 1 }`
* `PUT /attendance`: Marks attendance. Body: `{ "student_id": 1, "event_id": 1 }`
* `POST /feedback`: Submits feedback. Body: `{ "student_id": 1, "event_id": 1, "rating": 5 }`
* `GET /reports/event-popularity`: Shows which events are most popular.
* `GET /reports/student-participation/<student_id>`: Shows how many events a student attended.
* `GET /reports/top-active-students`: Shows the top 3 most active students.