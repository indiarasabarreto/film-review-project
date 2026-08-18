# Film Review Management Platform

## About The Project
A web-based film review management platform built with Django. This project was developed to demonstrate core backend development skills, including data modeling, Django ORM, and view/template rendering, tailored for a Junior Django Developer role.

## Features
* **Public Review List:** Displays all published film reviews.
* **Review Detail Page:** Shows the full content, rating, and metadata of a selected review.
* **Admin Dashboard:** Fully integrated Django Admin for managing users and reviews.
* **Data Modeling:** Custom `Review` model linked to the built-in Django `User` model, featuring status choices (Draft/Published) and rating scales.

## Technologies Used
* **Backend:** Python, Django
* **Database:** SQLite (Development)
* **Environment Management:** python-dotenv

## Getting Started

### Prerequisites
* Python 3.x
* pip

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/indiarasabarreto/film-review-project.git
   cd film-review-project
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install django python-dotenv
   ```
4. Set up environment variables:
   Create a `.env` file in the root directory (do not commit this file):
   ```env
   SECRET_KEY=your_secret_key_here
   DEBUG=True
   ```
5. Run database migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
6. Create a superuser to access the admin panel:
   ```bash
   python manage.py createsuperuser
   ```
7. Run the development server:
   ```bash
   python manage.py runserver
   ```
   Access the public site at `http://127.0.0.1:8000/` and the admin panel at `http://127.0.0.1:8000/admin/`.

## Contact
**Indiara Sá Barreto** - [LinkedIn](www.linkedin.com/in/indiara-sa-barreto) - indiara86@gmail.com