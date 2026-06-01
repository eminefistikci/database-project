from flask import Blueprint, request, jsonify
import sqlite3
import os

course_bp = Blueprint('course', __name__)

from routes.student import get_db_connection

# 1. Ana Sayfa Vitrini: Tüm Kursları ve Eğitmenleri Listele
@course_bp.route('/', methods=['GET'])
def get_all_courses():
    conn = get_db_connection()
    query = '''
        SELECT c.Id, c.Cname, c.Credit, COALESCE(i.Fname || ' ' || i.Lname, 'Not Assigned') AS Instructor 
        FROM COURSES c
        LEFT JOIN INSTRUCTORS i ON c.Ins_id = i.Id
    '''
    courses = conn.execute(query).fetchall()
    conn.close()
    return jsonify([dict(row) for row in courses])

# 2. Yönetim Formu: Yeni Kurs Ekle
@course_bp.route('/', methods=['POST'])
def create_course():
    data = request.json
    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO COURSES (Id, Cname, Ins_id, Credit) VALUES (?, ?, ?, ?)',
                     (data['id'], data['cname'], data['ins_id'], data['credit']))
        conn.commit()
        return jsonify({'success': True, 'message': 'Course added successfully!'}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    finally:
        conn.close()

# 3. Yönetim Formu: Kurs Sil
@course_bp.route('/<id>', methods=['DELETE'])
def delete_course(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM COURSES WHERE Id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True, 'message': 'Course deleted successfully!'})