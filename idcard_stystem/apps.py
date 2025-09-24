from django.apps import AppConfig
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Connect to MySQL database
def get_db_connection():
    connection = mysql.connector.connect(
        host='localhost',         # The MySQL server (use 'localhost' if it's on your local machine)
        user='root',         # Your MySQL username (replace with your actual username)
        password='wellcome123', # Your MySQL password (replace with your actual password)
        database='idcard_system' # The name of your existing database (replace with your actual database name)
    )
    return connection
    try:
        connection = mysql.connector.connect(
            host='localhost',         # The MySQL server (use 'localhost' if it's on your local machine)
            user='your_user',         # Your MySQL username (replace with your actual username)
            password='your_password', # Your MySQL password (replace with your actual password)
            database='idcard_stystem' # The name of your existing database (replace with your actual database name)
        )
        
        # Check if the connection was successful
        if connection.is_connected():
            print("Successfully connected to the database")
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

@app.route('/')
def index():
    # Connect to the database and fetch data
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)  # To get results as dictionaries
    cursor.execute('SELECT * FROM users;')  # SQL query to get all users (replace 'users' with your table name)
    users = cursor.fetchall()  # Fetch all rows
    connection.close()  # Always close the connection when done
    return render_template('home.html', users=users)
    if connection is None:
        return "Failed to connect to the database. Please check your connection settings."
    
    cursor = connection.cursor(dictionary=True)  # To get results as dictionaries
    cursor.execute('SELECT * FROM users;')  # SQL query to get all users (replace 'users' with your table name)
    users = cursor.fetchall()  # Fetch all rows
    connection.close()  # Always close the connection when done
    return render_template('home.html', users=users)


@app.route('/add', methods=['POST'])
def add_user():
    name = request.form['name']  # Get name from the form
    email = request.form['email']  # Get email from the form
    
    # Insert data into the 'users' table (replace 'users' with your actual table name)
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('INSERT INTO users (name, email) VALUES (%s, %s)', (name, email))
    connection.commit()  # Commit the transaction
    connection.close()  # Close the connection
    
    return redirect(url_for('index'))  # Redirect to the home page after adding a user

if __name__ == '__main__':
    app.run(debug=True)


class IdcardStystemConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'idcard_stystem'
