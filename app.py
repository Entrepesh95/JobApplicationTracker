from flask import Flask, jsonify, request

app = Flask(__name__)


applications = [
    {"id": 1, "company": "NatWest", "role": "Grad Developer", "status": "Applied"},
    {"id": 2, "company": "Monzo", "role": "Backend Intern", "status": "Interview"},
]

next_id = 3

@app.route("/", methods=["GET"])
def home():
    return "JOB application up and running bredda!"


@app.route("/applications", methods=["GET"])
def get_all_applications():
    return jsonify(applications)

@app.route("/applications", methods=["POST"])
def add_application():
    global next_id
    new_job = request.get_json()          
    new_job["id"] = next_id               
    applications.append(new_job)          
    next_id += 1                           
    return jsonify(new_job), 201 


if __name__ == "__main__":
    app.run(debug=True, port=5000)