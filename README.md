# Job Application Tracker

A web app I built to keep track of the jobs I apply to. You create an account,
log in, and then add applications, update their status, filter them, and delete
the ones you don't need. Each user has their own private list — you only ever see
your own applications.

I built this to practise **full-stack web development** — the front end (what you
see in the browser), the back end (the server behind the scenes), a database
(where everything is stored), and user accounts with secure login — all working
together.

## login/signup page
![login/signup](https://github.com/Entrepesh95/JobApplicationTracker/blob/main/jobmain.png)

## main page
![main page](https://github.com/Entrepesh95/JobApplicationTracker/blob/main/joblist.png)
---

## What it does
- **Create an account and log in** (each person has their own private list)
- Add a job application with the **company**, **role**, **status**, and an optional **link** to the job posting
- The **date applied is added automatically** by the server, so it's always correct
- Change an application's status from a dropdown (Applied, Interview, Offer, Rejected)
- Delete an application you no longer need
- **Filter** the list by status and by a date range
- Everything is saved in a database, so your data is still there when you come back
- **Log out** when you're done

---

## How it's built (and what each part means)

Each technology explained in plain terms:

- **Python** – the main programming language.
- **Flask** – a Python tool for building the *server*: the part that receives requests and sends back data.
- **SQLite** – a lightweight database that stores all the users and applications in a single file.
- **HTML** – the structure of the web pages.
- **CSS** – the styling: colours, spacing, and layout.
- **JavaScript** – makes the pages interactive and lets them talk to the server without reloading.
- **Sessions** – how the app remembers you're logged in as you move around (via a secure cookie).
- **pytest** – a tool for writing automated tests that check the app works.
- **GitHub Actions** – automatically runs those tests every time I push new code.

**In plain terms:** you log in, and from then on the server knows who you are. When
you add or change an application, JavaScript sends a message to the Flask server,
the server saves it to the database *under your account*, and the page updates to
show the result.

---

## Security

I paid attention to security, because handling user accounts means handling
people's data responsibly. Here's what the app does to stay safe:

- **Passwords are never stored.** When you sign up, your password is turned into a
  one-way scrambled "hash" and only the hash is saved. Even I can't see your real
  password, and if the database were ever stolen, the passwords couldn't be read.
- **Protection against SQL injection.** All database queries use safe placeholders
  (`?`) instead of gluing user input directly into the query, which blocks a common
  type of attack.
- **Login required.** The application pages and data can only be reached after
  logging in. Logged-out visitors are sent to the login page.
- **Users can only touch their own data.** Even when logged in, you can only view,
  edit, or delete *your own* applications — not anyone else's.

**A note on the secret key inside the code:**
you will notice that there is a secre_key inisde the app.py file, this key was used only for testing and learning purposes, normally in real production i understand that this must be contained apart using .env files and environment variables, away from the code so they are not exposed in public.

---

## How to run it on your own computer

1. Download or clone this project and open a terminal in the project folder.
2. Create a *virtual environment* (a private space for this project's tools):
   - On **Windows**: `python -m venv .venv` then `source .venv/Scripts/activate`
   - On **Mac/Linux**: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install what the app needs: `pip install -r requirements.txt`
4. Start the app: `python app.py`
5. Open your browser at `http://localhost:5000` — you'll be sent to the login page to create an account.

---

## EXPERIMENTS AND TESTS MADE WITH AI TO LEARN Testing and how CI pipes works

## Testing

With the help of AI (Claude) I wrote automated tests (using **pytest**) that check the main features work —
including signing up, that pages are properly blocked when you're *not* logged in,
and that a logged-in user can add and see their applications. Each test runs
against its own temporary database, so the tests never touch real data.

Run them with:

```
pytest
```

---

## Continuous Integration (CI)

This project uses **GitHub Actions**. Every time I push code to GitHub, it starts
up a fresh machine, installs the project, and runs all the tests automatically.
If anything is broken, I see a red mark; if everything passes, a green tick. This
means mistakes get caught straight away, before they cause problems.

---

## What I learned building this

- How a full-stack web app fits together: **browser ↔ server ↔ database**
- How to build a web server that handles different kinds of requests (view, add, update, delete)
- How to store and retrieve data from a database using **SQL**
- How to build **user accounts** with sign up, log in, and log out
- How to store passwords safely by **hashing** them
- The difference between **authentication** (who you are) and **authorization** (what you're allowed to touch)
- How to write automated **tests**, including tests that check security
- How to set up a **CI pipeline** so tests run automatically on every push
- How to put a project **online** (deploy it)

---

## Ideas for future improvements

- Add a **chart** showing applications by status and over time
- Let users add **notes** to each application
- Add a **PostgreSQL** database for a bigger, always-on version
- Rebuild the front end in **React**
