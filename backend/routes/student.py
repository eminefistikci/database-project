from flask import Blueprint, request, jsonify
import sqlite3
import os

student_bp = Blueprint('student', __name__)

def get_db_connection():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, '../database/academic.db')
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.row_factory = sqlite3.Row
    return conn

@student_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    student_id = data.get('student_id')
    
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM STUDENTS WHERE Id = ?', (student_id,)).fetchone()
    
    if not student:
        conn.close()
        return jsonify({'success': False, 'message': 'Student ID not found!'}), 404
    
    query = '''
        SELECT c.Id, c.Cname, c.Credit, COALESCE(i.Fname || ' ' || i.Lname, 'Not Assigned') AS Instructor
        FROM COURSES c
        JOIN ENROLLMENT e ON c.Id = e.Course_id
        LEFT JOIN INSTRUCTORS i ON c.Ins_id = i.Id
        WHERE e.Student_id = ?
    '''
    courses = conn.execute(query, (student_id,)).fetchall()
    conn.close()
    
    return jsonify({
        'success': True,
        'student': dict(student),
        'courses': [dict(row) for row in courses]
    })

@student_bp.route('/', methods=['POST'])
def create_student():
    data = request.json
    student_id = data.get('id')
    fname = data.get('fname')
    lname = data.get('lname')
    year = data.get('year')

    if not all([student_id, fname, lname, year]):
        return jsonify({'success': False, 'error': 'All fields (id, fname, lname, year) are required!'}), 400

    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO STUDENTS (Id, Fname, Lname, Year) VALUES (?, ?, ?, ?)',
                     (student_id, fname, lname, year))
        conn.commit()
        return jsonify({'success': True, 'message': 'Student added successfully!'}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    finally:
        conn.close()