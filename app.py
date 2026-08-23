import hashlib
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash

from DBConnection import Db

app = Flask(__name__)
app.secret_key = "ev_charging_secret_key"   # change in production


def hash_pw(pw):
    return hashlib.sha256(pw.encode()).hexdigest()


# ---------------- COMMON ----------------

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        username = request.form['username']
        password = request.form['password']
        db = Db()
        if db.select("select * from login where username=%s", (username,)):
            flash("Username already exists")
            return redirect(url_for('register'))
        user_id = db.insert("insert into user (name,email,user_type) values (%s,%s,%s)",
                             (name, email, 'user'))
        db.insert("insert into login (login_id,username,password,usertype) values (%s,%s,%s,%s)",
                   (user_id, username, hash_pw(password), 'user'))
        flash("Registered successfully. Please login.")
        return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = Db()
        rows = db.select("select * from login where username=%s and password=%s",
                          (username, hash_pw(password)))
        if rows:
            u = rows[0]
            session['uid'] = u['login_id']
            session['username'] = u['username']
            session['user_type'] = u['usertype']
            return redirect(url_for('admin_dashboard') if u['usertype'] == 'admin' else url_for('user_dashboard'))
        flash("Invalid username or password")
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route('/contact-us', methods=['GET', 'POST'])
def contact_us():
    if request.method == 'POST':
        db = Db()
        db.insert("insert into contact_us (name,email,feedback_date,feedback) values (%s,%s,%s,%s)",
                   (request.form['name'], request.form['email'],
                    datetime.now().strftime('%Y-%m-%d'), request.form['feedback']))
        flash("Thanks for your feedback!")
        return redirect(url_for('contact_us'))
    return render_template('contact.html')


# ---------------- USER ----------------

def require_user():
    return session.get('user_type') == 'user'


@app.route('/user-dashboard')
def user_dashboard():
    if not require_user():
        return redirect('/')
    db = Db()
    bookings = db.select("select * from bookings where login_id=%s order by booking_date desc",
                          (session['uid'],))
    return render_template('user/user-login-dashboard.html', bookings=bookings)


@app.route('/cancel-booking/<int:booking_id>', methods=['POST'])
def cancel_booking(booking_id):
    if not require_user():
        return redirect('/')
    db = Db()
    db.delete("delete from bookings where booking_id=%s and login_id=%s",
               (booking_id, session['uid']))
    flash("Booking cancelled")
    return redirect(url_for('user_dashboard'))


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if not require_user():
        return redirect('/')
    db = Db()
    if request.method == 'POST':
        f = request.form
        existing = db.select("select * from user_profile where user_id=%s", (session['uid'],))
        if existing:
            db.update("""update user_profile set first_name=%s,last_name=%s,email=%s,
                          phone_no=%s,address=%s where user_id=%s""",
                       (f['first_name'], f['last_name'], f['email'], f['phone_no'],
                        f['address'], session['uid']))
        else:
            db.insert("""insert into user_profile
                          (user_id,first_name,last_name,email,phone_no,address)
                          values (%s,%s,%s,%s,%s,%s)""",
                       (session['uid'], f['first_name'], f['last_name'], f['email'],
                        f['phone_no'], f['address']))
        flash("Profile updated")
        return redirect(url_for('profile'))
    rows = db.select("select * from user_profile where user_id=%s", (session['uid'],))
    return render_template('user/profile.html', profile=rows[0] if rows else None)


@app.route('/user_find_your_charger', methods=['GET', 'POST'])
def user_find_your_charger():
    if not require_user():
        return redirect('/')
    db = Db()
    if request.method == 'POST':
        return redirect(url_for('station_search',
                                 city=request.form.get('city'),
                                 charger_type=request.form.get('charger_type')))
    cities = db.select("select distinct city from admin_charging_station_list")
    types = db.select("select distinct charger_type from admin_charging_station_list")
    return render_template('user/user_find_your_charger.html', cities=cities, types=types)


@app.route('/station_search')
def station_search():
    if not require_user():
        return redirect('/')
    city = request.args.get('city')
    charger_type = request.args.get('charger_type')
    db = Db()
    rows = db.select("""select * from admin_charging_station_list
                         where city=%s and charger_type=%s and status='Active'""",
                      (city, charger_type))
    return render_template('user/station_search.html', data=rows, city=city, charger_type=charger_type)


@app.route('/booking-form')
def booking_form():
    if not require_user():
        return redirect('/')
    return render_template('user/booking_form.html',
                            station_name=request.args.get('station_name'),
                            city=request.args.get('city'),
                            port=request.args.get('port'))


@app.route('/book', methods=['POST'])
def book():
    if not require_user():
        return redirect('/')
    f = request.form
    db = Db()
    db.insert("""insert into bookings
                 (station_name,city,available_ports,booking_date,time_from,time_to,created_at,login_id)
                 values (%s,%s,%s,%s,%s,%s,%s,%s)""",
              (f['station_name'], f['city'], f['port'], f['booking_date'],
               f['time_from'], f['time_to'], datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
               session['uid']))
    flash("Booking successful!")
    return redirect(url_for('user_dashboard'))


# ---------------- ADMIN ----------------

def require_admin():
    return session.get('user_type') == 'admin'


@app.route('/admin-dashboard')
def admin_dashboard():
    if not require_admin():
        return redirect('/')
    return render_template('admin/dashboard.html')


@app.route('/admin/users')
def admin_users():
    if not require_admin():
        return redirect('/')
    db = Db()
    return render_template('admin/users.html', users=db.select("select * from user"))


@app.route('/admin/users/remove/<int:user_id>', methods=['POST'])
def admin_remove_user(user_id):
    if not require_admin():
        return redirect('/')
    Db().delete("delete from user where user_id=%s", (user_id,))
    return redirect(url_for('admin_users'))


@app.route('/admin/stations', methods=['GET', 'POST'])
def admin_stations():
    if not require_admin():
        return redirect('/')
    db = Db()
    if request.method == 'POST':
        f = request.form
        db.insert("""insert into admin_charging_station_list
                      (station_name,address,city,charger_type,available_ports,status)
                      values (%s,%s,%s,%s,%s,%s)""",
                   (f['station_name'], f['address'], f['city'], f['charger_type'],
                    f['available_ports'], f['status']))
        return redirect(url_for('admin_stations'))
    return render_template('admin/stations.html',
                            stations=db.select("select * from admin_charging_station_list"))


@app.route('/admin/stations/remove/<int:station_id>', methods=['POST'])
def admin_remove_station(station_id):
    if not require_admin():
        return redirect('/')
    Db().delete("delete from admin_charging_station_list where station_id=%s", (station_id,))
    return redirect(url_for('admin_stations'))


@app.route('/admin/bookings')
def admin_bookings():
    if not require_admin():
        return redirect('/')
    db = Db()
    return render_template('admin/bookings.html',
                            bookings=db.select("select * from bookings order by booking_date desc"))


@app.route('/admin/feedback')
def admin_feedback():
    if not require_admin():
        return redirect('/')
    db = Db()
    return render_template('admin/feedback.html',
                            feedback=db.select("select * from contact_us order by feedback_date desc"))


if __name__ == '__main__':
    app.run(debug=True)
