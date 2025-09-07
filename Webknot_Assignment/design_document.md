# Design Document: Campus Event Management API

This document explains how I designed and built the Campus Event Management API for the Webknot assignment.

---

## 1. Data to Track

The system mainly keeps track of four things:
- **Events** → name, type (Workshop, Fest, Seminar), date, and which college created it.  
- **Student Registrations** → which student joined which event.  
- **Attendance** → whether a registered student attended or not.  
- **Feedback** → rating (1 to 5) and optional comment after attending.  

---

## 2. Database Schema

I used one database for all colleges. To keep things organized, every student and event has a `college_id`.  

The tables I created are:

- **colleges**  
  - `id` (PK)  
  - `name`  

- **users** (stores both students and staff)  
  - `id` (PK)  
  - `name`  
  - `email`  
  - `role` (student or staff)  
  - `college_id` (FK → colleges.id)  

- **events**  
  - `id` (PK)  
  - `name`  
  - `type` (Workshop, Fest, Seminar, etc.)  
  - `event_date`  
  - `college_id` (FK → colleges.id)  
  - `created_by` (FK → users.id)  

- **registrations**  
  - `id` (PK)  
  - `student_id` (FK → users.id)  
  - `event_id` (FK → events.id)  
  - `attended` (boolean, default = FALSE)  
  - `UNIQUE(student_id, event_id)` → so the same student cannot register twice for the same event.  

- **feedback**  
  - `id` (PK)  
  - `registration_id` (FK → registrations.id)  
  - `rating` (1–5)  
  - `comment` (optional text)  

---

## 3. API Endpoints

I created simple REST APIs for each main action:

- **POST /register** → register a student for an event  
  Body: `{ "student_id": 1, "event_id": 2 }`  
  Response: `201 Created`  

- **PUT /attendance** → mark a student as attended  
  Body: `{ "student_id": 1, "event_id": 2 }`  
  Response: `200 OK`  

- **POST /feedback** → submit feedback  
  Body: `{ "student_id": 1, "event_id": 2, "rating": 5 }`  
  Response: `201 Created`  

- **GET /reports/event-popularity** → shows registration count for each event  

- **GET /reports/student-participation/<student_id>** → shows how many events a student attended  

- **GET /reports/top-active-students** → shows top 3 most active students (bonus feature)  

---

## 4. Workflows

### Registration
1. Student sends a `POST /register` request with student_id and event_id.  
2. System checks if already registered. If not, adds a new row in `registrations` with `attended = FALSE`.  
3. Returns `201 Created`.  

### Attendance
1. Staff/admin sends a `PUT /attendance` request.  
2. System finds the registration row and updates `attended = TRUE`.  
3. Returns `200 OK`.  

### Feedback
1. Student sends a `POST /feedback` request.  
2. System first checks if `attended = TRUE`.  
3. If yes → save rating. If no → return error.  

### Reports
- **Event Popularity** → counts how many registrations each event has.  
- **Student Participation** → shows total events attended by a student.  
- **Top Active Students** → ranks students by attendance count.  

---

## 5. Assumptions and Edge Cases

- Students and staff already exist in the `users` table.  
- I did not add login/authentication since this is just a prototype.  
- A student cannot register twice for the same event (handled with a UNIQUE constraint).  
- Feedback is only allowed after attendance is marked.  
- Cancelled events are not handled here but can be added later using a `status` field.  

---

## 6. Tools & Technologies

- **Flask (Python)** → for building the API  
- **SQLite** → simple database for testing  
- **Postman** → to test all endpoints  

---

## 7. Conclusion

The design is simple but it covers the main use cases: registration, attendance, feedback, and reports.  
It was a good learning project to practice how a backend system works for event management.  
