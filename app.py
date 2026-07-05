from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Configure SQLite Database
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'employees.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- DATABASE MODEL ---
class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    salary = db.Column(db.Float, nullable=False)

    def __init__(self, name, department, role, salary):
        self.name = name
        self.department = department
        self.role = role
        self.salary = salary

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "department": self.department,
            "role": self.role,
            "salary": self.salary
        }

# --- API ENDPOINTS ---

# 1. Add a new employee
@app.route('/employees', methods=['POST'])
def add_employee():
    data = request.get_json()
    new_employee = Employee(
        name=data['name'],
        department=data['department'],
        role=data['role'],
        salary=data['salary']
    )
    db.session.add(new_employee)
    db.session.commit()
    return jsonify({"message": "Employee added successfully", "employee": new_employee.to_dict()}), 201

# 2. Get all employees
@app.route('/employees', methods=['GET'])
def get_employees():
    employees = Employee.query.all()
    return jsonify([emp.to_dict() for emp in employees]), 200

# 3. Get a specific employee by ID
@app.route('/employees/<int:id>', methods=['GET'])
def get_employee(id):
    employee = Employee.query.get_or_404(id)
    return jsonify(employee.to_dict()), 200

# 4. Update an employee
@app.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    employee = Employee.query.get_or_404(id)
    data = request.get_json()
    
    employee.name = data.get('name', employee.name)
    employee.department = data.get('department', employee.department)
    employee.role = data.get('role', employee.role)
    employee.salary = data.get('salary', employee.salary)
    
    db.session.commit()
    return jsonify({"message": "Employee updated successfully", "employee": employee.to_dict()}), 200

# 5. Delete an employee
@app.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    employee = Employee.query.get_or_404(id)
    db.session.delete(employee)
    db.session.commit()
    return jsonify({"message": "Employee deleted successfully"}), 200

# --- RUN THE APP ---
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Creates the database file and tables on first run
    app.run(debug=True, port=5000)