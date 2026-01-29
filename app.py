"""
Flask Web Application for Railway Management System
Run this file to start the web server
"""
import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from utils.auth import login, signup, delete_account, get_account_details
from utils.tickets import book_ticket, get_user_tickets, get_ticket_by_id, cancel_ticket, get_tickets_by_phone
from functools import wraps
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')

def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page"""
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login_route():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Please fill in all fields.', 'error')
            return render_template('login.html')
        
        user = login(username, password)
        if user:
            session['username'] = user['username']
            session['user_data'] = user
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.', 'error')
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup_route():
    """Signup page"""
    if request.method == 'POST':
        fname = request.form.get('fname')
        lname = request.form.get('lname')
        username = request.form.get('username')
        password = request.form.get('password')
        phno = request.form.get('phno')
        gender = request.form.get('gender', 'N')
        
        if not all([fname, username, password, phno]):
            flash('Please fill in all required fields.', 'error')
            return render_template('signup.html')
        
        success, message = signup(fname, lname, username, password, phno, gender)
        if success:
            flash(message, 'success')
            return redirect(url_for('login_route'))
        else:
            flash(message, 'error')
    
    return render_template('signup.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    username = session['username']
    tickets = get_user_tickets(username)
    return render_template('dashboard.html', tickets=tickets, user_data=session.get('user_data'))

@app.route('/book', methods=['GET', 'POST'])
@login_required
def book():
    """Book a ticket"""
    if request.method == 'POST':
        username = session['username']
        name = request.form.get('name')
        phno = request.form.get('phno')
        age = request.form.get('age')
        gender = request.form.get('gender', 'N')
        from_station = request.form.get('from_station')
        to_station = request.form.get('to_station')
        date_str = request.form.get('date')
        
        if not all([name, phno, age, from_station, to_station, date_str]):
            flash('Please fill in all fields.', 'error')
            return render_template('book.html')
        
        success, result = book_ticket(username, name, phno, age, gender, from_station, to_station, date_str)
        if success:
            flash(f'Ticket booked successfully! Ticket ID: {result}', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash(f'Booking failed: {result}', 'error')
    
    return render_template('book.html')

@app.route('/tickets')
@login_required
def tickets():
    """View all tickets"""
    username = session['username']
    tickets = get_user_tickets(username)
    return render_template('tickets.html', tickets=tickets)

@app.route('/ticket/<int:ticket_id>')
@login_required
def ticket_detail(ticket_id):
    """View ticket details"""
    username = session['username']
    ticket = get_ticket_by_id(ticket_id, username)
    
    if not ticket:
        flash('Ticket not found or you do not have permission to view it.', 'error')
        return redirect(url_for('tickets'))
    
    return render_template('ticket_detail.html', ticket=ticket)

@app.route('/cancel/<int:ticket_id>', methods=['POST'])
@login_required
def cancel(ticket_id):
    """Cancel a ticket"""
    username = session['username']
    success, message = cancel_ticket(ticket_id, username)
    
    if success:
        flash(message, 'success')
    else:
        flash(message, 'error')
    
    return redirect(url_for('tickets'))

@app.route('/account')
@login_required
def account():
    """Account details page"""
    username = session['username']
    details = get_account_details(username)
    
    if not details:
        flash('Account details not found.', 'error')
        return redirect(url_for('dashboard'))
    
    return render_template('account.html', details=details)

@app.route('/delete_account', methods=['GET', 'POST'])
@login_required
def delete_account_route():
    """Delete account page"""
    if request.method == 'POST':
        username = session['username']
        password = request.form.get('password')
        
        if not password:
            flash('Please enter your password.', 'error')
            return render_template('delete_account.html')
        
        success, message = delete_account(username, password)
        if success:
            session.clear()
            flash(message, 'success')
            return redirect(url_for('index'))
        else:
            flash(message, 'error')
    
    return render_template('delete_account.html')

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5001))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    app.run(debug=debug, host='0.0.0.0', port=port)
