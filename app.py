from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'  # Change to your DB
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database models
class Student(db.Model):
    student_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    dob = db.Column(db.Date)

class Course(db.Model):
    course_id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(255))
    credits = db.Column(db.Integer)

class Enrollment(db.Model):
    enrollment_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.student_id'))
    course_id = db.Column(db.Integer, db.ForeignKey('course.course_id'))

class Grade(db.Model):
    grade_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.student_id'))
    course_id = db.Column(db.Integer, db.ForeignKey('course.course_id'))
    grade = db.Column(db.String(5))

# API Endpoints
@app.route('/add_student/', methods=['POST'])
def add_student():
    data = request.get_json()
    new_student = Student(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email'],
        dob=data['dob']
    )
    db.session.add(new_student)
    db.session.commit()
    return jsonify({'message': 'Student added successfully'}), 201

@app.route('/get_students/', methods=['GET'])
def get_students():
    students = Student.query.all()
    return jsonify([{'student_id': student.student_id, 'first_name': student.first_name,
                      'last_name': student.last_name, 'email': student.email, 'dob': student.dob} for student in students])

@app.route('/add_course/', methods=['POST'])
def add_course():
    data = request.get_json()
    new_course = Course(
        course_name=data['course_name'],
        credits=data['credits']
    )
    db.session.add(new_course)
    db.session.commit()
    return jsonify({'message': 'Course added successfully'}), 201

@app.route('/enroll_student/', methods=['POST'])
def enroll_student():
    data = request.get_json()
    enrollment = Enrollment(student_id=data['student_id'], course_id=data['course_id'])
    db.session.add(enrollment)
    db.session.commit()
    return jsonify({'message': 'Student enrolled successfully'}), 201

@app.route('/assign_grade/', methods=['POST'])
def assign_grade():
    data = request.get_json()
    new_grade = Grade(
        student_id=data['student_id'],
        course_id=data['course_id'],
        grade=data['grade']
    )
    db.session.add(new_grade)
    db.session.commit()
    return jsonify({'message': 'Grade assigned successfully'}), 201

@app.route('/generate_transcript/<int:student_id>', methods=['GET'])
def generate_transcript(student_id):
    student = Student.query.get(student_id)
    grades = Grade.query.filter_by(student_id=student_id).all()
    transcript = {'student_id': student_id, 'name': f'{student.first_name} {student.last_name}', 'courses': []}
    for grade in grades:
        course = Course.query.get(grade.course_id)
        transcript['courses'].append({'course_name': course.course_name, 'grade': grade.grade})
    return jsonify(transcript)

if __name__ == '__main__':
    db.create_all()  # Ensure tables are created
    app.run(debug=True)