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
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000, and http://127.0.0.1:8000/admin for the manager side.

Set `SECRET_KEY`, `DEBUG`, `DATABASE_URL` and email settings in a `.env` file for production. `render-build.sh` and `Procfile` deploy it to Render.

## Project structure
```
unistay/   project settings and URLs
hostels/   models (Hostel, RoomType, Amenity, RoomImage, Booking, StudentProfile,
           PaymentMethod, Transaction), views, forms and admin
templates/ public pages, auth and booking flow
```

## Author
**David Baraka Nyongesa** · [Portfolio](https://david-baraka.vercel.app) · daveeybaraka@gmail.com
