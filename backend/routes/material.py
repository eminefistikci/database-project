from flask import Blueprint, request, jsonify
import sqlite3
from routes.student import get_db_connection

material_bp = Blueprint('material', __name__)

# 1. Kursa Göre Materyalleri Getir (Sizin yazdığınız get_materials fonksiyonu)
@material_bp.route('/<course_id>', methods=['GET'])
def get_materials(course_id):
    conn = get_db_connection()
    query = 'SELECT Material_id, Title, Type, Url FROM COURSE_MATERIAL WHERE Course_id = ?'
    materials = conn.execute(query, (course_id,)).fetchall()
    conn.close()
    return jsonify({'materials': [dict(row) for row in materials]})

# 2. Yönetim Formu: Yeni Materyal Ekle
@material_bp.route('/', methods=['POST'])
def create_material():
    data = request.json
    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO COURSE_MATERIAL (Material_id, Course_id, Title, Type, Url) VALUES (?, ?, ?, ?, ?)',
                     (data['material_id'], data['course_id'], data['title'], data['type'], data['url']))
        conn.commit()
        return jsonify({'success': True, 'message': 'Material added successfully!'}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    finally:
        conn.close()

# 3. Yönetim Formu: Materyal Sil (Zayıf Varlık / Kompozit Anahtar Filtreli)
@material_bp.route('/<course_id>/<material_id>', methods=['DELETE'])
def delete_material(course_id, material_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM COURSE_MATERIAL WHERE Course_id = ? AND Material_id = ?', (course_id, material_id))
    conn.commit()
    conn.close()
    return jsonify({'success': True, 'message': 'Material deleted successfully!'})