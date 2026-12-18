
from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_FILE = os.path.join(BASE_DIR, "student.json")

@app.route('/students', methods=['GET'])
def get_students():
    try:
        with open(JSON_FILE, 'r', encoding='utf-8') as file:
            data = json.load(file)

        return jsonify(data)

    except json.JSONDecodeError as error:
        return jsonify({
            "error": "Invalid JSON file",
            "details": str(error)
        }), 500

    except FileNotFoundError:
        return jsonify({
            "error": "student.json file not found"
        }), 404

if __name__ == '__main__':
    app.run(debug=False, port=5000)
