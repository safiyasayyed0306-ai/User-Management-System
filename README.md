User Management System using Python, Streamlit & MySQL

A complete User Management System built using Python, Streamlit, and MySQL that demonstrates real-world CRUD operations with secure user authentication. The application provides functionality similar to modern web applications, allowing users to create accounts, log in, manage their profiles, update account details, and delete their accounts.

The project focuses on implementing database-driven application development with proper input validation, error handling, and modular programming practices.

Features
User Signup
Register new users with unique usernames.
Validate username length requirements.
Enforce strong password rules:
Minimum 8 characters
Uppercase letter
Lowercase letter
Number
Special character
Confirm password matching before registration.
Store user credentials securely in MySQL.
User Login
Authenticate users using stored database credentials.
Provide meaningful error messages for invalid login attempts.
Redirect users to a personalized welcome page after successful login.
Account Management
View welcome message after authentication.
Update username and password with validation checks.
Delete user accounts with confirmation.
Database Operations
Implement complete CRUD functionality:
Create new users
Read user information
Update account details
Delete accounts
Technologies Used
Python – Backend logic and application development
Streamlit – Interactive web-based user interface
MySQL – Persistent database storage
bcrypt – Secure password hashing
Learning Objectives

This project helps in understanding:

Database connectivity using Python
SQL queries and CRUD operations
Building interactive applications using Streamlit
Secure password handling
Input validation and error management
Modular programming practices
Project Structure
User_Management_System/
│
├── app.py              # Streamlit application interface
├── database.py         # MySQL connection and database operations
├── validation.py       # User input validation functions
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
How to Run
Clone the repository:
git clone <repository-url>
Install dependencies:
pip install -r requirements.txt
Configure MySQL database credentials.
Run the Streamlit application:
streamlit run app.py
Future Enhancements
Add email-based password recovery.
Implement role-based user access.
Add profile picture support.
Deploy the application using cloud services.
Improve UI design with advanced Streamlit components.
Author

Developed as a database management project to demonstrate Python, Streamlit, and MySQL integration.
