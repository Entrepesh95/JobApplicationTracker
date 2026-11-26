**Job Application Tracker**

this is a simple web application that allows you to track your job applications, you can filter them and also update along the process.
this project was built with the simple purpose to understand and learn how APIs work by building a full stack application.

**what it does:**
- Add a job application with the company, role, and status
- See all your applications in a list
- Change an application's status from a dropdown (Applied, Interview, Offer, Rejected)
- Delete an application you no longer need
- Filter the list to show only one status (for example, only "Interview")
- Everything is saved in a database, so your data is still there after you close and reopen the app

**the stack:**
- python
- flask
- SQLite
- HTML
- CSS
- JavaScript


**How to run it on your own computer:**
- Download or clone this project and open a terminal in the project folder.
- Create a virtual environment (a private space that holds this project's tools so they don't clash with other projects):
- On Windows: python -m venv .venv then source .venv/Scripts/activate
- On Mac/Linux: python3 -m venv .venv then source .venv/bin/activate
- Install what the app needs: pip install -r requirements.txt
- Start the app: python app.py
- Open your browser and go to http://localhost:5000

**Testing and CI experiments:**
I was able to made a few test with the help of Ai and create a pytest file and be able to test the main features of the project such as adding 
application, deleting them and see the workflow of how pytest actually works behind the scenes, which helps to automate tests faster.
the main reason to do this was to learn how to test each feature of the project faster and accurately.

also, i was able to experiment the creation of a pipeline CI through GitHub actions, which means that i can actually run my tests every time i push code,
and automatically runs my tests to catch a problem early.
the main purpose for this experiment was to see how to integrate code together and see the difference when breaking a code and making sure the changes done previously doesnt break the project.
