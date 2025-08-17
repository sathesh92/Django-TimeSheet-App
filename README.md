* Django TimeSheet App

A simple and professional Django web application to manage timesheets with login/logout authentication.

* Features

* User Authentication (Login / Logout)

*Personalized Welcome Message after Login

* Clean Home Page with Navbar (Login / Logout buttons)

* Responsive Design using Bootstrap

* Built with Django best practices

* Tech Stack

Backend: Django 5.x, Python 3.12+

Frontend: HTML, Bootstrap

Database: PostgresSQL,Pgadmin

Version Control: Git & GitHub

* Project Structure
Django-TimeSheet-App/
│── tracker/          # Main Django app (views, urls, templates)
│── templates/        # HTML templates
│── static/           # CSS / JS / Images
│── db.sqlite3        # Database file
│── manage.py         # Django project manager
│── README.md         # Project documentation
│── .gitignore        # Git ignore file

*Installation & Setup
 Clone the Repository
git clone https://github.com/<your-username>/Django-TimeSheet-App.git
cd Django-TimeSheet-App

*Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Mac/Linux

*Install Dependencies
pip install -r requirements.txt


(If you don’t have requirements.txt, run pip freeze > requirements.txt before pushing to GitHub)

*Run Migrations
python manage.py migrate

*Create Superuser (Admin)
python manage.py createsuperuser

*Start Development Server
python manage.py runserver


Now visit 👉 http://127.0.0.1:8000
