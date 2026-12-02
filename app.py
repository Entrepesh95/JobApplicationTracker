from functools import wraps
import sqlite3
from flask import Flask, jsonify, request, render_template, session, redirect
from datetime import date
from werkzeug.security import generate_password_hash, check_password_hash

#this creates the flask app which is our server
app = Flask(__name__)

app.secret_key = "ThisKeyhasbeenCreatedOnlyForTestingPurposes!"

DATABASE = "applications.db"

#creating and connecting to a database, this functions creates an open connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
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
            status TEXT NOT NULL,
            link TEXT,
            date_applied TEXT,
            user_id INTEGER
            )
    """)

    #creating the users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
        )
    """)

    # here we save the file
    conn.commit()
    #here we close the connection
    conn.close()


#here we run the database
init_db()


#this functions has been created with the purpose to guard the routes as a decorator
def login_required(f):
    @wraps(f)
    # here *args and **kwargs has been used in case there is many parameters/arguments on any function passed
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return jsonify({"error": "Not logged in"}), 401
        return f(*args, ** kwargs)
    return wrapper


# this function leads towards the main page
@app.route("/", methods=["GET"]) 
def home():
    # a check for when the user is logged in, to keep the session or redirects them to the login page
    if "user_id" not in session:
        return redirect("/login")
    
    return render_template("index.html", username=session["username"])
    


@app.route("/login", methods=["GET"])
def login_page():
    return render_template("login.html")



@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data["username"]
    password = data["password"]

    # check the username
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()

    #check if the user and password exists and its correct
    if user and check_password_hash(user["password_hash"], password):
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        return jsonify({"message": "logged in"}), 200
    else:
        return jsonify({"error": "invalid username or password, please try again.."}), 401


#this function will log out the user
@app.route("/logout")
def logout():
    #this will clean the session of the current logged in user
    session.clear()
    return redirect("/login")


# this functions is to get all the job applications
@app.route("/applications", methods=["GET"])
#a decorator to guard the route if the user is not signed in
@login_required
def get_all_applications():
    # getting the status from the url
    status_filter = request.args.get("status")

    query = "SELECT * FROM applications WHERE user_id = ?"
    params = [session["user_id"]]

    if status_filter:
        query += " AND status = ?"
        params.append(status_filter)


    conn = get_db_connection()
    cursor = conn.cursor()    
    cursor.execute(query, params)
    #we get all the rows as a list
    rows = cursor.fetchall()
    conn.close()
    # here we use list comprehension to turn the row list as a dict to be able to use it with JSON
    applications = [dict(row) for row in rows]
    return jsonify(applications)



#this function creates the user's account
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()
    username = data["username"]
    password = data["password"]

    #creating the hash password
    password_hash = generate_password_hash(password)

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash)
        )
        conn.commit()
        #throws an execption if the user is already taken
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({"error": f"The {username} username is already taken"}), 400

    conn.close()
    return jsonify({"message": "Account created"}), 201



# this function is to add a job application
@app.route("/applications", methods=["POST"])
@login_required
def add_application():
    new_job = request.get_json()
    # getting the actual date from the server
    today = date.today().isoformat()
    conn = get_db_connection()
    cursor = conn.cursor()
    # this query adds data into the db and the ? marks are to prevent sql injections when running querys instead of placing values with querys
    cursor.execute(
        "INSERT INTO applications (company, role, status, link, date_applied, user_id) VALUES (?, ?, ?, ?, ?, ?)",
        (new_job["company"], new_job["role"], new_job["status"], new_job.get("link", ""), today, session["user_id"])
    )
    conn.commit()
    #check the job has been added
    new_job["id"] = cursor.lastrowid
    new_job["date_applied"] = today
    conn.close()
    #return will send the application back with a status code to verify it worked.
    return jsonify(new_job), 201


# this function will update the job status
@app.route("/applications/<int:id>", methods=["PUT"])
@login_required
def update_Application(id):
    #grabbing the status
    data = request.get_json()

    conn = get_db_connection()
    cursor = conn.cursor()
    # run a query to target and update the status using the id from the url
    cursor.execute(
        "UPDATE applications SET status = ? WHERE id = ? AND user_id = ?", (data["status"], id, session["user_id"]))
    conn.commit()
    conn.close()
    return jsonify({"message": "job updated"})



# this function will delete a job application (we use <int:id> to target the id)
@app.route("/applications/<int:id>", methods=["DELETE"])
@login_required
def delete_jobApplication(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    # here we run a query to delete the job application using the id from the URL to target a specific item from the db
    cursor.execute(
        "DELETE FROM applications WHERE id = ? AND user_id = ?", (id, session["user_id"]))
    conn.commit()
    conn.close()
    return jsonify({"message": "job deleted"})
 


if __name__ == "__main__":
    app.run(debug=True, port=5000)