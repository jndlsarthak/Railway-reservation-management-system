# Railway Management System

A comprehensive Railway Ticket Management System built with Python, Flask, and MySQL. The system supports both a web interface and a terminal-based CLI.

## ✨ Features

- 🔐 **User Authentication**: Secure sign up, login, and account management
- 🎫 **Ticket Booking**: Book railway tickets with passenger details
- 📋 **Ticket Management**: View, check, and cancel tickets
- 👤 **Account Management**: View account details and delete account
- 🌐 **Web Interface**: Modern, responsive web UI built with Flask and Bootstrap
- 💻 **CLI Support**: Terminal-based interface for command-line users
- 🔒 **Security**: Password hashing, session management, and secure database connections

## 📁 Project Structure

```
Railway Management System/
├── app.py                 # Flask web application
├── main.py                # Terminal CLI application
├── config.py              # Database configuration
├── setup_database.py      # Database creation script
├── create_tables.py       # Table creation script
├── requirements.txt       # Python dependencies
├── env.example            # Environment variables template
├── .gitignore            # Git ignore file
├── utils/
│   ├── auth.py           # Authentication functions
│   ├── tickets.py        # Ticket management functions
│   └── database.py       # Database utility functions
├── templates/            # Flask HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── book.html
│   ├── tickets.html
│   ├── ticket_detail.html
│   ├── account.html
│   └── delete_account.html
└── static/
    └── css/
        └── style.css     # Custom styles
```

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- MySQL Server 5.7 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd "Railway Management System"
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   ```
   Edit `.env` and update with your MySQL credentials:
   ```env
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=railway
   ```

5. **Set up the database**
   ```bash
   # Create the database
   python setup_database.py
   
   # Create tables
   python create_tables.py
   ```

## 🎯 Usage

### Web Interface (Recommended)

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your browser**
   Navigate to `http://localhost:5000`

3. **Create an account** or **login** to start booking tickets

### Terminal Interface

1. **Run the CLI application**
   ```bash
   python main.py
   ```

2. **Follow the menu prompts** to:
   - Sign up for a new account
   - Sign in to existing account
   - Book tickets
   - View tickets
   - Cancel tickets
   - Manage account

## 🔧 Configuration

### Database Configuration

Edit `config.py` or set environment variables in `.env`:

- `DB_HOST`: MySQL host (default: localhost)
- `DB_USER`: MySQL username (default: root)
- `DB_PASSWORD`: MySQL password
- `DB_NAME`: Database name (default: railway)

### Flask Configuration

The Flask app runs on `http://0.0.0.0:5000` by default. To change this, edit `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

**Note**: Change `app.secret_key` in `app.py` for production use!

## 🗄️ Database Schema

### `user_accounts` Table
- `user_name` (PRIMARY KEY): Username
- `fname`: First name
- `lname`: Last name
- `password`: Hashed password
- `phno`: Phone number
- `gender`: Gender (M/F/N)
- `created_at`: Account creation timestamp

### `railway` Table
- `ticket_id` (PRIMARY KEY, AUTO_INCREMENT): Unique ticket ID
- `user_name` (FOREIGN KEY): Links to user_accounts
- `name`: Passenger name
- `phno`: Phone number
- `age`: Age
- `gender`: Gender
- `from_f`: Source station
- `to_t`: Destination station
- `date_d`: Travel date
- `created_at`: Booking timestamp

## 🔒 Security Features

- **Password Hashing**: Passwords are hashed using SHA256
- **Session Management**: Flask sessions for web interface
- **SQL Injection Protection**: Parameterized queries
- **User Isolation**: Users can only access their own tickets

## 🛠️ Development

### Running in Development Mode

The Flask app runs in debug mode by default. For production:

1. Set `FLASK_DEBUG=False` in `.env`
2. Change `app.secret_key` to a secure random string
3. Use a production WSGI server (e.g., Gunicorn)

### Code Structure

- **`config.py`**: Centralized configuration management
- **`utils/database.py`**: Database connection and query utilities
- **`utils/auth.py`**: Authentication and user management
- **`utils/tickets.py`**: Ticket booking and management
- **`app.py`**: Flask routes and web interface
- **`main.py`**: Terminal CLI interface

## 📝 Notes

- The system uses MySQL for data persistence
- Passwords are hashed before storage
- Tickets are linked to user accounts via foreign keys
- The terminal interface (`main.py`) and web interface (`app.py`) share the same backend functions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

Railway Management System - A Python project for managing railway ticket bookings.

---

**Made with ❤️ using Python, Flask, and MySQL**