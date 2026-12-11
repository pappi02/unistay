# UniStay – Student Hostel Booking

A Django web app that helps university students find and book hostel rooms near campus, and lets hostel managers run listings from the admin.

## Features
- **Browse hostels** by location, with room types (single, double, bedsitter), prices, amenities and photos
- **Hostel detail pages** with room galleries and a booking form
- **Student accounts** with registration, **email verification codes**, login and profile management
- **Bookings & payments:** choose a room type, pick a payment method and record transactions
- **Manager admin** (Django admin) for hostels, room types, amenities, images, bookings and transactions, with search and filters

## Tech stack
Python · Django 5 · PostgreSQL · Pillow · WhiteNoise · Gunicorn · Render

## Getting started
```bash
git clone https://github.com/pappi02/unistay.git
cd unistay
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp unistay/.env.example unistay/.env           # local settings (DEBUG on, SQLite)
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000, and http://127.0.0.1:8000/admin for the manager side.

Run the tests with `python manage.py test hostels`.

## Deploying to Render
`render.yaml` is a Render Blueprint: in Render choose **New > Blueprint**, pick this repo, and it creates the web service and a Postgres database. `render-build.sh` installs dependencies, collects static files and runs migrations on every deploy.

Environment variables (see `unistay/.env.example`):
- `DJANGO_SECRET_KEY` (required when `DJANGO_DEBUG` is off), `DJANGO_DEBUG`
- `DATABASE_URL` (Postgres in production; SQLite when unset)
- `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS` for a custom domain (the Render hostname is added automatically)
- `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` (Gmail app password), `DEFAULT_FROM_EMAIL`, `CONTACT_EMAIL`. Without a password, emails are printed to the log.

Uploaded photos live on the service disk, which Render wipes on each deploy, so move them to object storage before real use.

## Project structure
```
unistay/   project settings and URLs
hostels/   models (Hostel, RoomType, Amenity, RoomImage, Booking, StudentProfile,
           PaymentMethod, Transaction), views, forms and admin
templates/ public pages, auth and booking flow
```

## Author
**David Baraka Nyongesa** · [Portfolio](https://david-baraka.vercel.app) · daveeybaraka@gmail.com
