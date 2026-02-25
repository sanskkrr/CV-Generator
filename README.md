# 📝 CV Generator

A Django-based web application that allows users to create professional resumes and download them as PDF files.

---

## 🚀 Features

- Create resume profiles via web form
- Generate resumes in PDF format
- View list of saved profiles
- Delete existing resumes
- Clean and responsive UI using Bootstrap

---

## 🛠 Tech Stack

- Python
- Django
- HTML5
- Bootstrap 5
- SQLite
- pdfkit (wkhtmltopdf)

---

## 📂 Project Structure

- Home Page – Resume submission form
- List Page – Displays all created profiles
- Resume View – Generates downloadable PDF
- Delete Feature – Remove existing resumes

---

## ▶ How to Run Locally

1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/CV-Generator.git

	2.	Navigate into project directory
         cd CV-Generator
    3.	Create virtual environment
        python -m venv venv
    4.  Activate virtual environment
        source venv/bin/activate (mac/linux)
    5 . Install dependencies
        pip install -r requirements.txt
    6.	Run migrations
        python manage.py migrate
    7.  Start the development server
        python manage.py runserver