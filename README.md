# 🚗 Washify – Car Wash Booking & Management System

Washify is a full-stack web application developed using Django that simplifies the process of booking and managing car wash services. It provides a user-friendly platform for customers to schedule car washes, select service packages, make payments and track their bookings.

The application also includes a dedicated admin dashboard for managing bookings, updating service statuses and handling customer enquiries.

## ✨ Features

### Customer Module

- User registration and login
- Secure role-based authentication
- Browse Basic, Premium and Deluxe car wash packages
- Select available car washing points
- Schedule car wash appointments
- Enter vehicle details and pickup address
- Time-slot availability checking
- UPI QR-based payment interface
- Automatic GST calculation
- View booking history and payment status
- Rate and review washing points
- Submit enquiries and view admin responses

### Admin Module

- Dedicated admin dashboard
- Monitor total, pending and completed bookings
- View and filter customer bookings
- Update booking status
- Manage customer enquiries
- Respond to customer queries
- Manage application records

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Web page structure |
| CSS3 | Styling and layout |
| JavaScript | Client-side functionality |
| jQuery | Frontend interactions |
| SQLite | Database management |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Washify/
│
├── accounts/          # User authentication
├── bookings/          # Booking and payment management
├── carwash_project/   # Django project configuration
├── enquiries/         # Customer enquiry management
├── static/            # CSS, JavaScript and images
├── templates/         # HTML templates
├── db.sqlite3         # SQLite database
├── manage.py          # Django management commands
└── README.md          # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Abin-Scaria/Washify.git
cd Washify
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

For Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install Django==6.0.1
```

Python 3.12 or newer is required for Django 6.0.

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create a superuser

```bash
python manage.py createsuperuser
```

Assign the admin role through Django administration if required to access the custom admin dashboard.

### 6. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

Django Admin Panel:

http://127.0.0.1:8000/admin/

## 🔄 Application Workflow

1. Customer registers or logs into the application.
2. Selects a car wash package and washing point.
3. Enters vehicle details and pickup address.
4. Chooses an available date and time slot.
5. Submits the booking.
6. Accesses the UPI QR payment interface.
7. Tracks the booking and payment status.
8. Admin manages and updates the booking status.
9. Customer submits a review after service completion.

## 💳 Payment System

Washify provides a UPI QR-based payment interface with a GST breakdown and payment reference recording.

The current payment system is designed for demonstration purposes and relies on user confirmation rather than automatic payment gateway verification.

## 🎯 Project Objectives

- Simplify the car wash booking process.
- Reduce manual appointment management.
- Provide a convenient digital platform for customers.
- Improve communication between customers and administrators.
- Demonstrate full-stack web development using Django.

## 🚀 Future Enhancements

- Real-time payment gateway integration
- Email and SMS notifications
- Live vehicle pickup and delivery tracking
- Advanced analytics and reporting
- Cloud database integration
- Production deployment

## 👨‍💻 Author

**Abin Scaria**

GitHub: [Abin-Scaria](https://github.com/Abin-Scaria)

---

⭐ If you find this project useful, consider giving it a star!
