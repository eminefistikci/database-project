from flask import Flask
from flask_cors import CORS
from routes.student import student_bp
from routes.course import course_bp
from routes.material import material_bp
from routes.instructor import instructor_bp

app = Flask(__name__)
CORS(app) 

app.register_blueprint(student_bp, url_prefix='/api/students')
app.register_blueprint(course_bp, url_prefix='/api/courses')
app.register_blueprint(material_bp, url_prefix='/api/materials')
app.register_blueprint(instructor_bp, url_prefix='/api/instructors')

if __name__ == '__main__':
    app.run(debug=True, port=8080)