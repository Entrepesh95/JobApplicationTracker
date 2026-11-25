import sqlite3
from flask import Flask, jsonify, request, render_template

#this creates the flask app which is our server
app = Flask(__name__)


#creating and connecting to a database, this functions creates an open connection
def get_db_connection():
    conn = sqlite3.connect("applications.db")
    # this line of code converts the row into a readable by column name like a dictionary row["company"] instead of calling row[0], row[1]
    conn.row_factory = sqlite3.Row
    return conn

# this functions makes sure that the table exixts, if not it will create it
def init_db():
    #this calls the function above to open up a connection
    conn = get_db_connection()
    # we create an object to be able to run sql queries
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEST NOT NULL
            )
    """)
    # here we save the file
    conn.commit()
    #here we close the connection
    conn.close()


#here we run the database
init_db()



# this function leads towards the main page
@app.route("/", methods=["GET"]) 
def home():
    return render_template("index.html")


# this functions is to get all the job applications
@app.route("/applications", methods=["GET"])
def get_all_applications():
    # getting the status from the url
    status_filter = request.args.get("status")
    conn = get_db_connection()
    cursor = conn.cursor()

    if status_filter:
        cursor.execute("SELECT * FROM applications WHERE status = ?", (status_filter,))

    else:
        # we run the query to the db to obtain the data
        cursor.execute("SELECT * FROM applications")
        
    #we get all the rows as a list
    rows = cursor.fetchall()
    conn.close()
    # here we use list comprehension to turn the row list as a dict to be able to use it with JSON
    applications = [dict(row) for row in rows]
    return jsonify(applications)


# this function is to add a job application
@app.route("/applications", methods=["POST"])
def add_application():
    new_job = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    # this query adds data into the db and the ? marks are to prevent sql injections when running querys instead of placing values with querys
    cursor.execute(
        "INSERT INTO applications (company, role, status) VALUES (?, ?, ?)",
        (new_job["company"], new_job["role"], new_job["status"])
    )
    conn.commit()
    #check the job has been added
    new_job["id"] = cursor.lastrowid
    conn.close()
    #return will send the application back with a status code to verify it worked.
    return jsonify(new_job), 201


# this function will update the job status
@app.route("/applications/<int:id>", methods=["PUT"])
def update_Application(id):
    #grabbing the status
    data = request.get_json()

    conn = get_db_connection()
    cursor = conn.cursor()
    # run a query to target and update the status using the id from the url
    cursor.execute(
        "UPDATE applications SET status = ? WHERE id = ?", (data["status"], id))
    conn.commit()
    conn.close()
    return jsonify({"message": "job updated"})



# this function will delete a job application (we use <int:id> to target the id)
@app.route("/applications/<int:id>", methods=["DELETE"])
def delete_jobApplication(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    # here we run a query to delete the job application using the id from the URL to target a specific item from the db
    cursor.execute(
        "DELETE FROM applications WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "job deleted"})
 


if __name__ == "__main__":
    app.run(debug=True, port=5000)