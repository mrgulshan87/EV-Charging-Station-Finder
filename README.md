# ⚡ EV Charging Station Finder & Slot Booking System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-black)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)

A full-stack web application that helps electric vehicle owners locate nearby
charging stations, check real-time availability, and reserve a charging slot
in advance — eliminating the wait-and-hope problem of showing up to a station
with no free port. 

## ✨ Features

- 🔎 **Search by city & charger type** — filter stations across 6 major Indian cities
- 📅 **Advance slot booking** — pick a date, time window, and port
- 📊 **User dashboard** — view and cancel upcoming bookings
- 👤 **Profile management** — register, log in, update contact details
- 🛠️ **Admin panel** — manage stations, users, bookings, and feedback
- 💬 **Contact / feedback form**
- 🎨 **Animated, responsive UI** — full-screen hero scene with live charging animation

## 🧱 Tech Stack

| Layer      | Technology            |
|------------|------------------------|
| Backend    | Python, Flask           |
| Database   | MySQL (via PyMySQL)     |
| Frontend   | HTML, CSS, Bootstrap 5, Jinja2 |
| Graphics   | Hand-built animated SVG |

## 📂 Project Structure

```
ev_project/
├── app.py                  # Flask routes & app entry point
├── DBConnection.py         # Database wrapper (reads credentials from env vars)
├── schema.sql              # Database schema + seed admin login
├── additional_stations.sql # 150+ seed charging stations across 6 cities
├── requirements.txt
├── static/
│   ├── style.css
│   ├── ev-hero.svg         # Animated homepage illustration
│   └── ev-bg.svg
└── templates/
    ├── base.html, index.html, login.html, register.html, contact.html
    ├── user/                # dashboard, profile, booking, station search
    └── admin/               # stations, users, bookings, feedback
```

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/mrgulshan87/EV-Charging-Station-Finder.git
cd EV-Charging-Station-Finder/ev_project
```

### 2. Set up a virtual environment
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows
source .venv/bin/activate       # macOS/Linux
```

### 3. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Set up the database
Start MySQL, then run:
```bash
mysql -u root -p < schema.sql
mysql -u root -p < additional_stations.sql
```
(Or open both files in MySQL Workbench and execute them.)

### 5. Configure credentials
Copy `.env.example` to `.env` and fill in your MySQL password, **or** just set
these as environment variables — `DBConnection.py` reads them at runtime and
falls back to safe local defaults if unset:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=ev_charging_db
```

### 6. Run the app
```bash
python app.py
```
Visit **http://127.0.0.1:5000**

**Demo login:** `admin` / `admin123`

## 📸 Screenshots

_See the `templates/` folder or run the app locally to view the live UI —
homepage hero, station search, booking flow, and admin dashboard._

## 🗺️ Roadmap

- [ ] Email/SMS booking notifications
- [ ] Geolocation-based "nearest station" search
- [ ] Online payment gateway integration
- [ ] Deploy to a live cloud host

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👤 Author

**Gulshan Kumar Kushwaha**
[GitHub](https://github.com/mrgulshan87) · [LinkedIn](https://linkedin.com/in/gulshan-kumar-kushwaha-b62282214)
