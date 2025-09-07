-- Drop tables if they exist to ensure a clean setup
DROP TABLE IF EXISTS feedback;
DROP TABLE IF EXISTS registrations;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS colleges;

-- Create the colleges table
CREATE TABLE colleges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

-- Create the users table for students and staff
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    role TEXT NOT NULL CHECK(role IN ('student', 'staff')),
    college_id INTEGER,
    FOREIGN KEY(college_id) REFERENCES colleges(id)
);

-- Create the events table
CREATE TABLE events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT CHECK(type IN ('Workshop', 'Fest', 'Seminar')),
    event_date TEXT NOT NULL,
    college_id INTEGER,
    created_by INTEGER,
    FOREIGN KEY(college_id) REFERENCES colleges(id),
    FOREIGN KEY(created_by) REFERENCES users(id)
);

-- Create the registrations table to link students and events
CREATE TABLE registrations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    event_id INTEGER,
    attended BOOLEAN DEFAULT FALSE,
    FOREIGN KEY(student_id) REFERENCES users(id),
    FOREIGN KEY(event_id) REFERENCES events(id),
    UNIQUE(student_id, event_id)
);

-- Create the feedback table
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    registration_id INTEGER UNIQUE, -- A student can only give feedback once per registration
    rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
    comment TEXT,
    FOREIGN KEY(registration_id) REFERENCES registrations(id)
);