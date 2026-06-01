from flask import Blueprint, request, jsonify
from routes.student import get_db_connection

instructor_bp = Blueprint('instructor', __name__)

@instructor_bp.route('/', methods=['POST'])
def create_instructor():
    data = request.json
    instructor_id = data.get('id')
    fname = data.get('fname')
    lname = data.get('lname')
    department = data.get('department')

    if not all([instructor_id, fname, lname, department]):
        return jsonify({'success': False, 'error': 'All fields (id, fname, lname, department) are required!'}), 400

    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO INSTRUCTORS (Id, Fname, Lname, Department) VALUES (?, ?, ?, ?)',
                     (instructor_id, fname, lname, department))
        conn.commit()
        return jsonify({'success': True, 'message': 'Instructor added successfully!'}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    finally:
        conn.close()

@instructor_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    instructor_id = data.get('instructor_id')

    if not instructor_id:
        return jsonify({'success': False, 'error': 'Instructor ID is required!'}), 400

    conn = get_db_connection()
    instructor = conn.execute('SELECT * FROM INSTRUCTORS WHERE Id = ?', (instructor_id,)).fetchone()

    if not instructor:
        conn.close()
        return jsonify({'success': False, 'message': 'Instructor ID not found!'}), 404

    # Fetch courses taught by this instructor
    query = '''
        SELECT Id, Cname, Credit
        FROM COURSES
        WHERE Ins_id = ?
    '''
    courses = conn.execute(query, (instructor_id,)).fetchall()
    conn.close()

    return jsonify({
        'success': True,
        'instructor': dict(instructor),
        'courses': [dict(row) for row in courses]
    })
