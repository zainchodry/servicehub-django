
# ServiceHub - Digital Marketplace for Services

ServiceHub is a Django-based platform where customers can find and book services (like plumbing, electrician, tutoring, etc.), and providers can list their services, manage bookings, and track their work.

---

## 🚀 Features
- User Authentication (Register, Login, Logout)
- Two User Types: **Customer** and **Provider**
- Service Listings with Categories
- Booking System with Status (Pending, Accepted, Rejected, Completed)
- Dashboard (different for Providers and Customers)
- Bootstrap-based UI with Alerts & Navbar
- Role-based Navigation (Login/Register for guests, full menu for logged-in users)
- Extendable for Payments, Reviews, Notifications

---

## 🛠️ Tech Stack
- **Backend**: Django 4.x (Python 3.8+)
- **Frontend**: Bootstrap 5
- **Database**: SQLite (default), easily switchable to PostgreSQL/MySQL
- **Authentication**: Django built-in auth system
- **Forms**: Django Forms & ModelForms

---

## 📂 Project Structure
```
servicehub/
│── accounts/       # User accounts, authentication, profile
│── services/       # Service categories & listings
│── bookings/       # Bookings system
│── dashboard/      # User dashboard
│── templates/      # Shared templates (base.html, etc.)
│── static/         # CSS, JS, images
│── manage.py
```

---

## ⚙️ Installation Guide

### 1. Clone Repository
```bash
git clone https://github.com/zainchodry/servicehub-django.git
cd servicehub-django
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```
Visit: `http://127.0.0.1:8000/`

---

## 🔑 Default URLs
- `/accounts/login/` → Login
- `/accounts/register/` → Register
- `/services/` → Service Listings
- `/bookings/` → My Bookings
- `/dashboard/` → Custom Dashboard
- `/admin/` → Django Admin

---

## 📌 Usage Workflow
1. New users **register** as Customer or Provider.
2. Customers can **browse services** and **make bookings**.
3. Providers can **list services** and **see incoming bookings**.
4. Dashboard shows relevant data depending on user type.

---

## 🔮 Future Enhancements
- Payments integration (Stripe/PayPal)
- Service Reviews & Ratings
- Notifications (Email, SMS, Push)
- Search & Filtering with GeoDjango
- API (Django REST Framework)

---

## 🤝 Contributing
Contributions are welcome! Fork this repo, make changes, and create a pull request.

---

## 📜 License
This project is licensed under the MIT License.