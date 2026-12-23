# Blood Donor Finder System (Django)

A simple academic project to connect blood donors with people who need blood,
based on blood group and location.

## Tech Stack
- Python + Django
- SQLite (default, no setup needed)
- HTML, CSS, Bootstrap 5 (via CDN)

## Setup Instructions

```bash
# 1. Create & activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py makemigrations
python manage.py migrate

# 4. Create an admin (superuser) account
python manage.py createsuperuser

# 5. Run the development server
python manage.py runserver
```

Now open http://127.0.0.1:8000/ in your browser.

- Django Admin panel: http://127.0.0.1:8000/admin/

## How to Use

1. Register as either a **Donor** or **Blood Seeker**.
2. **Donors**: create your profile (blood group, location, phone, age), set
   your availability, and accept/reject incoming requests.
3. **Seekers**: search for donors by blood group and/or location, and send a
   blood request to any available donor. Track your request status
   (Pending / Accepted / Rejected).
4. **Admin**: log in to `/admin/` to manage users, donor profiles, and
   requests.

## Project Structure

- `donors/` — the single Django app containing all models, views, forms,
  templates, and URLs.
- `blood_donor_finder/` — project settings and root URL configuration.
- `static/donors/` — CSS and JS files.
- `db.sqlite3` — created automatically after running migrations.
