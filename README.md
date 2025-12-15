# Rent4u - Car Rental Django Project

A complete car rental management system built with Django.

## Features

- **User Authentication**: Register, login, and logout functionality
- **Car Catalog**: Browse and search available cars
- **Booking System**: Book cars with date selection and location details
- **Booking Management**: View your booking history
- **Contact Form**: Submit inquiries and messages
- **Admin Panel**: Full admin interface for managing cars, bookings, and contacts

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py migrate
```

3. Create a superuser (if not already created):
```bash
python manage.py createsuperuser
```

4. Add sample cars (optional):
```bash
python manage.py add_sample_cars
```

## Running the Server

```bash
python manage.py runserver
```

Then visit `http://127.0.0.1:8000` in your browser.

## Admin Access

Access the admin panel at `http://127.0.0.1:8000/admin/` using your superuser credentials.

## Project Structure

- `myapp/`: Main Django application
  - `models.py`: Database models (Car, Booking, Contact)
  - `views.py`: View functions for all pages
  - `urls.py`: URL routing
  - `admin.py`: Admin interface configuration
  - `management/commands/`: Custom management commands

- `template/`: HTML templates
  - `base.html`: Base template with navigation
  - `index.html`: Homepage
  - `car.html`: Car listing page
  - `book_car.html`: Car booking page
  - `my_bookings.html`: User bookings page
  - `contact.html`: Contact form
  - `login.html`: Login page
  - `register.html`: Registration page

- `static/`: Static files (CSS, JavaScript, images)
- `media/`: User uploaded files (car images)

## Database Models

### Car
- Name, brand, model, year
- Price per day
- Image upload
- Description
- Availability status

### Booking
- User (ForeignKey)
- Car (ForeignKey)
- Pick-up and drop locations
- Pick-up and return dates
- Total price (calculated)
- Status (pending, confirmed, completed, cancelled)

### Contact
- Name, phone, email
- Message
- Reply status

## Usage

1. **Browse Cars**: Visit the homepage or `/car/` to see available cars
2. **Search Cars**: Use the search functionality on the car listing page
3. **Register/Login**: Create an account or login to make bookings
4. **Book a Car**: Click on any car and fill in the booking form
5. **View Bookings**: Check your booking history at `/my-bookings/`
6. **Contact**: Submit inquiries through the contact form

## Adding More Cars

You can add cars through:
1. **Admin Panel**: Login to admin and add cars manually
2. **Management Command**: Run `python manage.py add_sample_cars` (won't duplicate existing cars)

## Notes

- Car images are optional - if no image is uploaded, a default placeholder will be shown
- Booking dates must be valid (return date after pick-up date)
- Total price is automatically calculated based on rental days and car price
- All forms include validation and error messages

## Development

This project uses:
- Django 5.2.8
- Pillow (for image handling)
- SQLite database (default)

For production deployment, consider:
- Using PostgreSQL or MySQL
- Setting up proper static file serving
- Configuring media file storage (AWS S3, etc.)
- Setting DEBUG = False
- Configuring ALLOWED_HOSTS

