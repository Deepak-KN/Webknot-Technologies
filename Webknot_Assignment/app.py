import sqlite3
from flask import Flask, request, jsonify

# --- Basic Setup ---
app = Flask(__name__)
DATABASE = 'campus_events.db'

# --- Helper Function ---
def get_db_connection():
    """Establishes a connection to the database."""
    conn = sqlite3.connect(DATABASE)
    # This line makes the database return rows as dictionaries, which is more convenient
    conn.row_factory = sqlite3.Row
    return conn

# --- API Endpoints ---

@app.route('/')
def index():
    """A simple welcome route to confirm the API is running."""
    return "<h1>Campus Event Management API</h1><p>The server is running.</p>"

# 1. Endpoint to Register a Student for an Event
@app.route('/register', methods=['POST'])
def register_student():
    """
    Registers a student for an event.
    Expects JSON body: { "student_id": <int>, "event_id": <int> }
    """
    data = request.get_json()
    student_id = data.get('student_id')
    event_id = data.get('event_id')

    if not student_id or not event_id:
        return jsonify({'error': 'Missing student_id or event_id'}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO registrations (student_id, event_id) VALUES (?, ?)", (student_id, event_id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Registration successful'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Student is already registered for this event'}), 409
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

# 2. Endpoint to Mark Attendance
@app.route('/attendance', methods=['PUT'])
def mark_attendance():
    """
    Marks a student as attended for a specific event.
    Expects JSON body: { "student_id": <int>, "event_id": <int> }
    """
    data = request.get_json()
    student_id = data.get('student_id')
    event_id = data.get('event_id')

    if not student_id or not event_id:
        return jsonify({'error': 'Missing student_id or event_id'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    # Find the registration and update the 'attended' status
    cursor.execute("UPDATE registrations SET attended = TRUE WHERE student_id = ? AND event_id = ?", (student_id, event_id))
    conn.commit()
    
    # Check if any row was actually updated
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'error': 'Registration not found for this student and event'}), 404

    conn.close()
    return jsonify({'message': 'Attendance marked successfully'}), 200

# 3. Endpoint to Collect Feedback
@app.route('/feedback', methods=['POST'])
def collect_feedback():
    """
    Collects feedback from a student for an event they attended.
    Expects JSON body: { "student_id": <int>, "event_id": <int>, "rating": <int> }
    """
    data = request.get_json()
    student_id = data.get('student_id')
    event_id = data.get('event_id')
    rating = data.get('rating')

    if not all([student_id, event_id, rating]):
        return jsonify({'error': 'Missing student_id, event_id, or rating'}), 400
    
    if not 1 <= rating <= 5:
        return jsonify({'error': 'Rating must be between 1 and 5'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    # First, find the registration_id and check if the student attended
    cursor.execute("SELECT id, attended FROM registrations WHERE student_id = ? AND event_id = ?", (student_id, event_id))
    registration = cursor.fetchone()

    if not registration:
        conn.close()
        return jsonify({'error': 'Student is not registered for this event'}), 404
    
    if not registration['attended']:
        conn.close()
        return jsonify({'error': 'Feedback can only be submitted for attended events'}), 403

    try:
        registration_id = registration['id']
        cursor.execute("INSERT INTO feedback (registration_id, rating) VALUES (?, ?)", (registration_id, rating))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Feedback submitted successfully'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Feedback already submitted for this event registration'}), 409
    except Exception as e:
        return jsonify({'error': f'An unexpected error occurred: {str(e)}'}), 500

# --- Reporting Endpoints ---

# 4. Report: Event Popularity
@app.route('/reports/event-popularity', methods=['GET'])
def event_popularity():
    """Returns a list of events sorted by the number of registrations."""
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        SELECT e.name, COUNT(r.id) as registration_count
        FROM events e
        LEFT JOIN registrations r ON e.id = r.event_id
        GROUP BY e.id
        ORDER BY registration_count DESC;
    """
    cursor.execute(query)
    report = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(report), 200

# 5. Report: Student Participation
@app.route('/reports/student-participation/<int:student_id>', methods=['GET'])
def student_participation(student_id):
    """Returns the number of events a specific student attended."""
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        SELECT COUNT(id) as events_attended
        FROM registrations
        WHERE student_id = ? AND attended = TRUE;
    """
    cursor.execute(query, (student_id,))
    result = cursor.fetchone()
    conn.close()

    if result:
        return jsonify({'student_id': student_id, 'events_attended': result['events_attended']}), 200
    else:
        return jsonify({'error': 'Student not found or has not attended any events'}), 404

# 6. Bonus Report: Top 3 Most Active Students
@app.route('/reports/top-active-students', methods=['GET'])
def top_active_students():
    """Returns the top 3 students by the number of events attended."""
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        SELECT u.name, COUNT(r.event_id) AS events_attended
        FROM users u
        JOIN registrations r ON u.id = r.student_id
        WHERE r.attended = TRUE AND u.role = 'student'
        GROUP BY u.id
        ORDER BY events_attended DESC
        LIMIT 3;
    """
    cursor.execute(query)
    report = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(report), 200

# --- Main Execution Block ---
if __name__ == '__main__':
    # The setup_database() function from the initial setup is no longer needed here,
    # as the database is created once when you first run the app.
    # We run the app on port 5000 and enable debug mode for development.
    app.run(debug=True, port=5000)
