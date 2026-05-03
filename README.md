# Lawyer Case Diary

A full-stack web application for lawyers to manage their case listings, including current cases and new cases to be filed.

## Features

- View current cases with next hearing dates
- View new cases to be filed
- Add new cases to either category
- Data stored in SQLite database
- RESTful API backend with Flask

## Deployment

### Local Deployment

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   python app.py
   ```

3. Open `http://localhost:5000` in a web browser.

### Online Deployment

For production deployment, use a WSGI server like Gunicorn and deploy to a cloud platform (Heroku, Render, AWS, etc.).

Example with Gunicorn:
```
pip install gunicorn
gunicorn app:app
```

Ensure the database file `cases.db` is included in your deployment.

## API Endpoints

- `GET /cases?type=current` - Get current cases
- `GET /cases?type=new` - Get new cases to be filed
- `POST /cases` - Add a new case (JSON body: {parties, case_no, next_date, action, case_type})

## Files

- `case-diary.html`: Frontend HTML with Bootstrap styling
- `script.js`: JavaScript for API interaction and UI updates
- `app.py`: Flask backend server
- `requirements.txt`: Python dependencies
- `cases.db`: SQLite database (created automatically)

## Data

Initial data is loaded into the database on first run. The database persists data across sessions.