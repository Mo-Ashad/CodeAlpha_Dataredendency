from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import sqlite3
from datetime import datetime
import os

# Optional: load environment variables from a .env file if python-dotenv is installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

# Initialize Flask app
app = Flask(__name__)

# Config from environment with safe defaults
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret')
# Database file path (can be overridden with env var DATABASE)
DATABASE = os.environ.get('DATABASE', 'students.db')

# ============================================
# DATABASE FUNCTIONS
# ============================================

def init_db():
    """
    Initialize database and create table if it doesn't exist.
    Called automatically when app starts.
    """
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Create students table with required columns
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()


def get_db():
    """
    Get database connection with Row factory for dict-like access.
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def check_duplicate(email, phone):
    """
    Check if email or phone already exists in database.
    Returns True if duplicate found, False otherwise.
    """
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        # Use parameterized query to prevent SQL injection
        cursor.execute('SELECT * FROM students WHERE email = ? OR phone = ?', 
                      (email, phone))
        result = cursor.fetchone()
        conn.close()
        
        return result is not None
    except Exception as e:
        print(f"Database Error: {e}")
        return False


def get_total_records():
    """Get total number of student records in database."""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM students')
        count = cursor.fetchone()[0]
        conn.close()
        return count
    except Exception as e:
        print(f"Database Error: {e}")
        return 0


def get_duplicate_count():
    """
    Get count of duplicate records.
    Duplicates are identified by same email OR same phone.
    """
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        # Count records that have email duplicates
        cursor.execute('''
            SELECT COUNT(*) FROM (
                SELECT id FROM students 
                WHERE email IN (SELECT email FROM students GROUP BY email HAVING COUNT(*) > 1)
                OR phone IN (SELECT phone FROM students GROUP BY phone HAVING COUNT(*) > 1)
            )
        ''')
        
        count = cursor.fetchone()[0]
        conn.close()
        return count
    except Exception as e:
        print(f"Database Error: {e}")
        return 0


def get_clean_records():
    """Get count of clean records (total - duplicates)."""
    total = get_total_records()
    duplicates = get_duplicate_count()
    return max(0, total - duplicates)


def get_all_records():
    """Fetch all student records from database."""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students ORDER BY created_at DESC')
        records = cursor.fetchall()
        conn.close()
        return records
    except Exception as e:
        print(f"Database Error: {e}")
        return []


def get_duplicate_records():
    """
    Get all records that are duplicates.
    A record is a duplicate if it shares email OR phone with another record.
    """
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM students 
            WHERE email IN (SELECT email FROM students GROUP BY email HAVING COUNT(*) > 1)
            OR phone IN (SELECT phone FROM students GROUP BY phone HAVING COUNT(*) > 1)
            ORDER BY email, phone, created_at
        ''')
        
        records = cursor.fetchall()
        conn.close()
        return records
    except Exception as e:
        print(f"Database Error: {e}")
        return []


# ============================================
# FLASK ROUTES
# ============================================

@app.route('/')
def index():
    """
    Dashboard - Main page showing stats and add record form.
    GET / - Render index.html
    """
    return render_template('index.html')


@app.route('/add', methods=['POST'])
def add_record():
    """
    Handle adding new student record with duplicate checking.
    POST /add - Receive form data and insert into database.
    
    Form data: name, email, phone, course
    Checks: email and phone uniqueness
    """
    try:
        # Get form data
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        course = request.form.get('course', '').strip()
        
        # Validate all fields are provided
        if not all([name, email, phone, course]):
            flash('All fields are required!', 'error')
            return redirect(url_for('index'))
        
        # Check if duplicate exists by email or phone
        if check_duplicate(email, phone):
            flash('⚠️ Duplicate record found! Email or Phone already exists.', 'error')
            return redirect(url_for('index'))
        
        # Insert record into database
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO students (name, email, phone, course)
            VALUES (?, ?, ?, ?)
        ''', (name, email, phone, course))
        
        conn.commit()
        conn.close()
        
        flash('✓ Record added successfully!', 'success')
        return redirect(url_for('index'))
    
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/view')
def view_records():
    """
    GET /view - Display all student records.
    Fetches all records from database and renders view.html
    """
    try:
        records = get_all_records()
        return render_template('view.html', records=records)
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/duplicates')
def find_duplicates():
    """
    GET /duplicates - Find and display duplicate records.
    Shows all records that have duplicate email OR phone.
    """
    try:
        records = get_duplicate_records()
        return render_template('duplicates.html', records=records)
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/remove')
def remove_duplicates():
    """
    GET /remove - Remove duplicate records automatically.
    Keeps the oldest record of each duplicate group, deletes newer ones.
    """
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        # Find IDs of duplicate records to remove
        # Keep only the oldest (MIN(id)) of each email+phone combination
        cursor.execute('''
            SELECT id FROM students 
            WHERE id NOT IN (
                SELECT MIN(id) FROM students 
                GROUP BY email, phone
            )
        ''')
        
        duplicate_ids = [row[0] for row in cursor.fetchall()]
        
        # Delete duplicate records if found
        if duplicate_ids:
            placeholders = ','.join('?' * len(duplicate_ids))
            cursor.execute(f'DELETE FROM students WHERE id IN ({placeholders})', 
                          duplicate_ids)
            conn.commit()
            flash(f'✓ Removed {len(duplicate_ids)} duplicate records!', 'success')
        else:
            flash('No duplicates found to remove.', 'info')
        
        conn.close()
        return redirect(url_for('index'))
    
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/stats')
def get_stats():
    """
    GET /stats - Return statistics as JSON.
    Returns: {total_records, duplicate_records, clean_records}
    
    Used for dynamically updating dashboard stats cards.
    """
    try:
        stats = {
            'total_records': get_total_records(),
            'duplicate_records': get_duplicate_count(),
            'clean_records': get_clean_records()
        }
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================
# APP STARTUP
# ============================================

_db_initialized = False

@app.before_request
def _ensure_db_initialized():
    """Initialize the database once on the first incoming request."""
    global _db_initialized
    if not _db_initialized:
        try:
            init_db()
        except Exception:
            pass
        _db_initialized = True


if __name__ == '__main__':
    # Create database when app starts
    init_db()
    
    # Run Flask development server
    # Access at http://localhost:5000
    app.run(debug=True)
