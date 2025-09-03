# 🛒 Django Simple eCommerce Project

A simple eCommerce web application built using Django. It supports basic features like product listing, add to cart, user authentication (signup/login/logout), order placement, and a light/dark theme toggle.

---

## 🔥 Features

- 🌓 Light/Dark Theme Toggle
- 🛍️ Product Listing
- 🛒 Add Items to Cart
- 📦 Place Orders
- 👤 User Signup, Login & Logout
- 🖼️ Screenshot Support in README

---

## 📸 Screenshots

### 🏠 Home Page (Light Theme)
![Home Light](screenshots/homepage.png)

### 🏠 Home Page (Dark Theme)
![Home Dark](screenshots/dark-homepage.png)

### 🛒 Cart Page
![Cart](screenshots/cart.png)

### 👤 Signup Page
![Order](screenshots/signup.png)

### 👤 Login Page
![Login](screenshots/login.png)

### 📦 Order Confirmation
![Order](screenshots/order.png)


---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/devilAtlastBreath/Simple-EcommerceApp01.git
cd Simple-EcommerceApp01

```

### 2. How to get Start
```bash
# Create virtual environment
virtual env

# Activate it

# On Windows:
env\Scripts\activate

# On macOS/Linux:
source env/bin/activate

# Makemigration and Migrate
python manage.py makemigrations
python manage.py migrate

## Create Super User to create Categories and Products
python manage.py createsuperuser

## Display or Run Application on Server
python manage.py runserver

```