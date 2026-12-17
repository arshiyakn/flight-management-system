# Flight Management System

A web-based Flight Management and Reservation System developed using **Python, Django 5.2, and SQLite**. The application allows users to explore available flights, select seats, complete a demo payment process, and manage their bookings.

## Features

- **Flight Listing:** View available flights with departure, arrival, and ticket pricing details.
- **Flight Details:** Check flight information and available seats.
- **Seat Reservation:** Select the number of seats and calculate the total booking amount.
- **Demo Payment:** Complete a simulated payment and generate a booking reference.
- **User Authentication:** User registration, login, and logout.
- **My Bookings:** View personal booking history.
- **Seat Management:** Automatically update available seats after successful booking.
- **Admin Dashboard:** Manage flights and bookings through Django Admin.

## Technologies Used

- **Backend:** Python, Django 5.2
- **Frontend:** HTML, CSS, Bootstrap 5
- **Database:** SQLite
- **Authentication:** Django Authentication System
- **Testing:** Django Test Framework

## Booking Workflow

1. Browse available flights.
2. Select a flight and enter the required number of seats.
3. Review the calculated ticket price.
4. Proceed to the demo payment page.
5. Confirm the booking.
6. Receive a unique payment reference.
7. View the reservation under My Bookings.

## Database Models

**Flight**
- Flight number
- Origin and destination
- Departure and arrival times
- Total seats
- Available seats
- Ticket price

**Booking**
- User
- Flight
- Number of seats
- Total amount
- Payment status
- Payment reference
- Booking timestamp

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd flight_management/flight_mgmt
   ```

3. Install Django:

   ```bash
   pip install "Django>=5.2,<5.3"
   ```

4. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Open the application:

   `http://127.0.0.1:8000/`

## Admin Panel

Access Django Admin at:

`http://127.0.0.1:8000/admin/`

Create an administrator account using:

```bash
python manage.py createsuperuser
```

## Testing

Run the automated test suite:

```bash
python manage.py test
```

The tests cover user registration, authentication, booking validation, payment processing, seat availability, and booking history.

## Current Limitations

- Payment processing is simulated; no real payment gateway is integrated.
- Flight cancellation and refunds are not implemented.
- Email notifications are not available.
- Flight date-based availability search is not implemented.
- Production deployment and security configurations require further work.

## Future Improvements

- Integrate a real payment gateway.
- Implement flight search and filtering.
- Add booking cancellation and refund functionality.
- Introduce email booking confirmations.
- Implement date-based flight availability.
- Configure production deployment.

---

**Note:** This project is developed for learning and demonstration purposes. The payment functionality is a demo and does not process real transactions.
