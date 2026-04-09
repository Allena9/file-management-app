# FileVault - File Upload & Storage

A web-based file upload and storage service built with Django. Users can upload files with titles and descriptions, view all uploaded files in a table, and delete files with a confirmation step. Includes form validation (file size limits, title requirements) and uses an SQLite database to persist file metadata.

## Instructions for Build and Use

[Software Demo]https://youtu.be/PF14DjKc50I

Steps to build and/or run the software:

1. Install dependencies: `pip install -r requirements.txt`
2. Run database migrations: `python manage.py migrate`
3. Start the development server: `python manage.py runserver`

Instructions for using the software:

1. Open `http://127.0.0.1:8000/` in your browser
2. Fill in a title (at least 3 characters), an optional description, and select a file (max 5 MB) then click "Upload"
3. Click a file's title to download it, or click "Delete" to remove it

## Development Environment

To recreate the development environment, you need the following software and/or libraries with the specified versions:

* Python 3.9+
* Django 4.2 (`pip install -r requirements.txt`)
* SQLite (included with Python)

## Useful Websites to Learn More

I found these websites useful in developing this software:

* [Django Documentation](https://docs.djangoproject.com/en/4.2/)
* [Django Tutorial - Real Python](https://realpython.com/get-started-with-django-1/)
* [Django File Uploads Documentation](https://docs.djangoproject.com/en/4.2/topics/http/file-uploads/)

## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] Add user authentication so each user has their own private files
* [ ] Add drag-and-drop file uploading
* [ ] Add search and filtering for uploaded files
