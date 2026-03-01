import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

client = MongoClient(os.getenv("MONGO_URI"))
db = client.potro_academy
courses_col = db.courses

@app.route('/')
def index():
    return jsonify({"status": "Potro Academy API Online"})

@app.route('/courses', methods=['GET'])
def get_courses():
    try:
        courses = list(courses_col.find({}, {"_id": 0}))
        return jsonify(courses)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/courses/<course_id>', methods=['GET'])
def get_course(course_id):
    try:
        course = courses_col.find_one({"course_id": course_id}, {"_id": 0})
        if course:
            return jsonify(course)
        return jsonify({"message": "Curso no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/courses', methods=['POST'])
def create_course():
    try:
        data = request.get_json()
        if courses_col.find_one({"course_id": data['course_id']}):
            return jsonify({"message": "El ID del curso ya existe"}), 400
        courses_col.insert_one(data)
        return jsonify({"message": "Curso creado exitosamente"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/courses/<course_id>', methods=['PUT'])
def update_course(course_id):
    try:
        data = request.get_json()
        result = courses_col.update_one({"course_id": course_id}, {"$set": data})
        if result.matched_count > 0:
            return jsonify({"message": "Curso actualizado"})
        return jsonify({"message": "Curso no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/courses/<course_id>', methods=['DELETE'])
def delete_course(course_id):
    try:
        result = courses_col.delete_one({"course_id": course_id})
        if result.deleted_count > 0:
            return jsonify({"message": "Curso eliminado"})
        return jsonify({"message": "Curso no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Render asigna un puerto en la variable de entorno PORT
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)